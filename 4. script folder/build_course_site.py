"""Build the learner website of the whole course: one page with an overview (learning route map),
every module, exercise, assessment, cheat sheet, template and the Very Hard Way lessons.

Usage (from the repo root):
    python "4. script folder/build_course_site.py"          # writes docs/site/index.html
    python "4. script folder/build_course_site.py" --out x.html

Instructor material (docs/instructor/: answer keys, final-exam banks, bug catalogue), audits and
drafts are left out on purpose: the site is for learners. Links to them, and to code in tests/ or
practice-app/, show the file path instead of a dead link. Standard library only.
"""
import argparse
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mdsite import Renderer, slug, split_row  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = DOCS / "site" / "index.html"
TEMPLATE = pathlib.Path(__file__).resolve().parent / "templates" / "course_site.html"
# Handbooks published beside index.html (made by sanitize_handbooks.py, identifiers removed).
HANDBOOK_DIR = (DOCS / "site" / "handbook").resolve()
HANDBOOKS = [
    ("robot-framework-handbook.html", "คู่มือช่าง Robot Framework", "22 บท · อ่านก่อนทำ Workbook"),
    ("robot-framework-field-manual.html", "คู่มือช่าง ภาค 2 · Field Manual", "11 หัวข้อ · XPath, โครงไฟล์, กับดักหน้างาน"),
]
E = html.escape

# Learner groups of 01-course-overview.md §1 -> module codes they take (the page also shows the
# table's own words next to the buttons). Supplements (M01b, Workbook, Very Hard Way) stay optional.
CORE = [f"M{n:02d}" for n in range(1, 23)]
GROUP_MODULES = [
    (CORE, ["M06", "M07", "M08"]),                                                  # Manual tester
    (CORE, []),                                                                     # Student / career change
    ([c for c in CORE if c not in ("M06", "M08")], []),                             # Developer -> SDET
    (["M02"] + [f"M{n}" for n in range(15, 23)], []),                               # Automation engineer -> lead
]
# Extra practice to point at from a module page (from docs/exercises/README.md).
EXTRA = {
    "m09": ["pw-ex"], "m10": ["pw-ex"], "m11": ["workbook", "assignments", "robot-ex"],
    "m12": ["workbook", "assignments", "robot-ex"], "m15": ["vhw"], "m17": ["pw-ex"],
}
EXTRA["m11"].insert(0, "rsb")
EXTRA["m12"].insert(0, "rsb")
# Lesson series in their own folder: docs/<folder>/README.md + NN-*.md -> "<prefix>", "<prefix>-NN"
TRACKS = {
    "very-hard-way": ("vhw", "ภาคเสริม · Test Automation the (Very) Hard Way"),
    "robot-step-by-step": ("rsb", "ภาคเสริม · Robot Framework ทีละขั้น"),
}


def track_of(pid):
    """("vhw", kicker) when pid is a track README or lesson, else None."""
    for prefix, kicker in TRACKS.values():
        if pid == prefix or pid.startswith(prefix + "-"):
            return prefix, kicker
    return None


def page_id(rel):
    """docs-relative posix path -> page id (ASCII), or None when the file is not on the site."""
    p = pathlib.PurePosixPath(rel)
    parts = p.parts
    if rel == "01-course-overview.md":
        return "overview"
    if parts[0] in ("instructor", "audit", "site") or len(parts) == 1:
        return None
    stem = p.stem
    if parts[0] == "modules":
        return "modules" if stem == "README" else stem.split("-")[0].lower()
    if parts[0] == "assessments":
        return "sa" if stem == "README" else stem.split("-")[0].lower()
    if parts[0] == "exercises":
        if len(parts) == 2:
            return "exercises"
        return {"robot": {"README": "robot-ex", "workbook": "workbook", "assignments": "assignments"},
                "playwright": {"README": "pw-ex"}}.get(parts[1], {}).get(stem)
    if parts[0] == "cheatsheets":
        return "cs-" + stem.replace("-cheatsheet", "")
    if parts[0] == "templates":
        return "tpl-" + stem.replace("-template", "")
    if parts[0] in TRACKS and len(parts) == 2:
        prefix = TRACKS[parts[0]][0]
        if stem == "README":
            return prefix
        m = re.match(r"(\d\d)-", p.name)
        return f"{prefix}-{m.group(1)}" if m else None
    return None


def collect():
    files = {}
    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(DOCS).as_posix()
        pid = page_id(rel)
        if pid:
            files[pid] = path
    return files


def make_resolver(src, ids_by_path, pid):
    def resolve(target):
        if re.match(r"https?://", target):
            return "url", target
        path, _, anchor = target.partition("#")
        if not path:
            return "page", f"{pid}|{anchor}" if anchor else pid
        full = (src.parent / path).resolve()
        cand = [full] + ([full / "README.md"] if full.is_dir() or path.endswith("/") else [])
        for c in cand:
            if c in ids_by_path:
                return "page", ids_by_path[c] + (f"|{anchor}" if anchor else "")
        if full.exists() and full.parent == HANDBOOK_DIR:
            return "local", f"handbook/{full.name}" + (f"#{anchor}" if anchor else "")
        if full.exists():
            try:
                return "file", full.relative_to(ROOT).as_posix() + ("/" if full.is_dir() else "")
            except ValueError:
                return "missing", target
        return "missing", target
    return resolve


def strip_footer(lines):
    """Drop a trailing '[← prev] · [next →]' line (and the rule above it): the page draws its own pager."""
    while lines and not lines[-1].strip():
        lines.pop()
    if lines and ("←" in lines[-1] or "→" in lines[-1]) and ".md)" in lines[-1]:
        lines.pop()
        while lines and (not lines[-1].strip() or lines[-1].strip() == "---"):
            lines.pop()
    return lines


def quiz_count(text):
    m = re.search(r"^## ✅ Check Your Understanding\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return 0
    before_answers = m.group(1).split("<details>")[0]
    return len(re.findall(r"^\d+\. ", before_answers, re.M))


def parse_route(overview_text):
    """Rows of the module table in 01-course-overview.md §3 -> list of dicts in learning order."""
    sec = re.search(r"^## 3\..*?\n(.*?)(?=^## )", overview_text, re.M | re.S).group(1)
    rows = [split_row(l) for l in sec.splitlines() if l.startswith("|")][2:]
    route, level = [], ""
    for cells in rows:
        if len(cells) < 5:
            continue
        lvl, mod, name, hours, prio = cells[:5]
        if lvl:
            level = re.sub(r"\*", "", lvl).strip()
        link = re.search(r"\[([^\]]+)\]\(([^)]+)\)", mod or name)
        if not link:
            continue
        label = re.sub(r"\*", "", link.group(1)).strip()
        target = link.group(2)
        is_sa = not mod
        clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", name)
        clean = re.sub(r"[*🏁]", "", clean).strip()
        route.append({"level": level, "label": label, "target": target, "name": clean, "hours": hours.strip(),
                      "prio": prio.strip(), "sa": is_sa, "supp": clean.startswith("ภาคเสริม")})
    return route


def parse_groups(overview_text):
    sec = re.search(r"^## 1\..*?\n(.*?)(?=^## )", overview_text, re.M | re.S).group(1)
    return [split_row(l) for l in sec.splitlines() if l.startswith("|")][2:]


def parse_weights(overview_text):
    sec = re.search(r"^## 5\..*?\n(.*?)(?=^## )", overview_text, re.M | re.S).group(1)
    rows = [split_row(l) for l in sec.splitlines() if l.startswith("|")][2:]
    rule = re.search(r"^\*\*เกณฑ์จบหลักสูตร:\*\*.*$", sec, re.M).group(0)
    return rows, rule


def build():
    files = collect()
    ids_by_path = {p.resolve(): pid for pid, p in files.items()}
    overview_text = files["overview"].read_text(encoding="utf-8")
    route = parse_route(overview_text)
    for r in route:
        r["id"] = ids_by_path.get((DOCS / r["target"]).resolve())
    missing = [r["target"] for r in route if not r["id"]]
    if missing:
        raise SystemExit(f"route targets not on the site: {missing}")

    # learning order: route first, then everything else grouped
    order = [r["id"] for r in route]
    track_seq = {prefix: [prefix] + sorted(k for k in files if k.startswith(prefix + "-"))
                 for prefix, _ in TRACKS.values()}
    groups_nav = []
    level_names = []
    for r in route:
        if r["level"] not in level_names:
            level_names.append(r["level"])
    for lv in level_names:
        groups_nav.append((lv, [r["id"] for r in route if r["level"] == lv]))
    more = ["exercises", "pw-ex", "robot-ex", "assignments", "sa", "modules"]
    cheats = sorted(k for k in files if k.startswith("cs-"))
    tpls = sorted(k for k in files if k.startswith("tpl-"))
    groups_nav.append(("แบบฝึกและการสอบ (หน้ารวม)", [k for k in more if k in files]))
    groups_nav.append(("Cheat sheets และแม่แบบเอกสาร", cheats + tpls))

    pages, titles, meta = {}, {}, {}
    for pid, path in files.items():
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        h1 = next((l[2:].strip() for l in lines if l.startswith("# ")), path.stem)
        body = lines[lines.index(next(l for l in lines if l.startswith("# "))) + 1:] if any(
            l.startswith("# ") for l in lines) else lines
        lead = ""
        k = 0
        while k < len(body) and not body[k].strip():
            k += 1
        lead_lines = []
        while k < len(body) and body[k].startswith(">"):
            lead_lines.append(body[k][1:].strip())
            k += 1
        if lead_lines:
            lead = " ".join(l for l in lead_lines if l)
            body = body[k:]
        body = strip_footer(body)
        num = pid[4:] if pid.startswith("vhw-") else ""
        r = Renderer(make_resolver(path, ids_by_path, pid), page_id=pid,
                     checks_cmd=f"python tools/vhw_check.py {num}" if num and num not in ("00", "01") else None)
        lead_html = r.inline(lead) if lead else ""
        html_body = r.blocks(body)
        code, name = "", h1
        m = re.match(r"(M\d\d[a-z]?|SA\d|\d\d) [—·-] (.*)", h1)
        if m:
            code, name = m.group(1), m.group(2)
        name = re.sub(r"^[^\w<]+", "", name)  # drop a leading emoji such as "✍️ " from the title
        meta_name_html = r.inline(name)        # h1 may hold `code`
        name = name.replace("`", "")           # plain text for sidebar, pager, route map and tab title
        titles[pid] = (code, name)
        meta[pid] = {"name_html": meta_name_html, "headings": r.headings, "quiz": quiz_count(text) if pid[0] == "m" else 0,
                     "lead": lead_html, "body": html_body}
        pages[pid] = path

    def label(pid):
        code, name = titles[pid]
        return f"{code} · {name}" if code else name

    # ---------- per-page HTML ----------
    seq_main = order
    arts = []
    sa_after = {}
    last_sa = None
    for r in reversed(route):
        if r["sa"]:
            last_sa = r["id"]
        else:
            sa_after[r["id"]] = last_sa
    route_by_id = {r["id"]: r for r in route}
    for pid in files:
        code, name = titles[pid]
        mt = meta[pid]
        kicker = ""
        if pid in route_by_id:
            rr = route_by_id[pid]
            kicker = f"{rr['level']} · {rr['hours']} ชม." if rr["hours"] else rr["level"]
        elif track_of(pid):
            kicker = track_of(pid)[1]
        elif pid.startswith("cs-"):
            kicker = "Cheat sheet"
        elif pid.startswith("tpl-"):
            kicker = "แม่แบบเอกสาร"
        else:
            kicker = "แบบฝึกและการสอบ"
        chips = []
        labs = [h for h in mt["headings"] if h[0] == 2 and "Lab" in h[2] and h[2].startswith("🧪")]
        for lv, hid, text in mt["headings"]:
            if lv != 2:
                continue
            if "Objectives" in text:
                chips.append((hid, "วัตถุประสงค์"))
            elif "Check Your Understanding" in text:
                chips.append((hid, f"แบบทดสอบท้ายบท ({mt['quiz']} ข้อ)" if mt["quiz"] else "แบบทดสอบท้ายบท"))
            elif "Checklist" in text:
                chips.append((hid, "Checklist ประเมินตัวเอง"))
        if labs:
            chips.insert(1 if chips else 0, (labs[0][1], f"Lab ({len(labs)})"))
        chip_html = "".join(f'<a class="chip" href="#{pid}" data-sec="{E(h)}">{E(t)}</a>' for h, t in chips)
        practice = ""
        if labs or EXTRA.get(pid) or sa_after.get(pid):
            items = "".join(
                f'<li><a href="#{pid}" data-sec="{E(h)}">{E(re.sub(r"^🧪 ", "", t))}</a></li>' for _, h, t in labs)
            for x in EXTRA.get(pid, []):
                if x in titles:
                    items += f'<li><a href="#{x}">{E(label(x))}</a> <small>แบบฝึกเพิ่ม</small></li>'
            if pid in ("m11", "m12"):
                for fn, title, _ in HANDBOOKS:
                    items += f'<li><a href="handbook/{fn}">{E(title)}</a> <small>คู่มืออ้างอิง</small></li>'
            if sa_after.get(pid):
                items += f'<li><a href="#{sa_after[pid]}">{E(label(sa_after[pid]))}</a> <small>สอบปฏิบัติเมื่อจบ level นี้</small></li>'
            practice = f'<aside class="practice"><p class="lab">แบบฝึกของบทนี้</p><ul>{items}</ul></aside>'
        seq = track_seq[track_of(pid)[0]] if track_of(pid) else (seq_main if pid in seq_main else [])
        pager = ""
        if pid in seq:
            k = seq.index(pid)
            if k:
                pager += f'<a class="prev" href="#{seq[k - 1]}"><small>ก่อนหน้า</small>{E(label(seq[k - 1]))}</a>'
            if k + 1 < len(seq):
                pager += f'<a class="next" href="#{seq[k + 1]}"><small>ถัดไป</small>{E(label(seq[k + 1]))}</a>'
        trackable = (pid[0] == "m" and pid != "modules") or bool(track_of(pid) and "-" in pid)
        done = (f'<div class="done"><label><input type="checkbox" id="done-{pid}" data-page="{pid}"> '
                f'เรียนบทนี้จบแล้ว</label></div>') if trackable else ""
        big = E(code) if code else ""
        arts.append(
            f'<article id="{pid}" class="page" hidden>'
            f'<header class="lhead{" has-num" if big else ""}">{f"<div class=num>{big}</div>" if big else ""}<div>'
            + (f'<p class="kicker">{E(kicker)}</p>' if not (mt["lead"] and pid in route_by_id) else "")
            + f'<h1>{mt["name_html"]}</h1>'
            + (f'<p class="lead">{mt["lead"]}</p>' if mt["lead"] else "")
            + (f'<nav class="chips">{chip_html}</nav>' if chip_html else "")
            + f'</div></header>{practice}<div class="body">{mt["body"]}</div>{done}'
            f'<nav class="pager">{pager}</nav></article>')

    # ---------- sidebar ----------
    nav = '<p class="mod">เริ่มที่นี่</p>' + "".join(
        f'<a href="#{i}" data-id="{i}"><span>{t}</span></a>'
        for i, t in (("home", "หน้าแรก · เส้นทางการเรียน"), ("exams", "ข้อสอบและการประเมิน"),
                     ("overview", "รายละเอียดหลักสูตร")))
    for g, ids in groups_nav:
        nav += f'<p class="mod">{E(g)}</p>'
        for i in ids:
            code, name = titles[i]
            nav += f'<a href="#{i}" data-id="{i}"><b>{E(code)}</b><span>{E(name)}</span></a>'

    # ---------- home: route map ----------
    group_rows = parse_groups(overview_text)
    group_data = []
    for (mods, focus), row in zip(GROUP_MODULES, group_rows):
        ids = [i for i in (c.lower() for c in mods) if i in titles]
        group_data.append({"who": row[0], "start": row[1], "path": row[2], "ids": ids, "focus": [f.lower() for f in focus]})
    route_html = ""
    for lv in level_names:
        stops = ""
        for r in [x for x in route if x["level"] == lv]:
            cls = "stop sa" if r["sa"] else ("stop supp" if r["supp"] else "stop")
            code, name = titles[r["id"]]
            short = r["label"] if not r["sa"] else r["label"].replace("Skills Assessment ", "SA")
            hours = f'<i>{E(r["hours"])} ชม.</i>' if r["hours"] else ""
            stops += (f'<a class="{cls}" href="#{r["id"]}" data-id="{r["id"]}"><b>{E(short)}</b>'
                      f'<span>{E(name if not r["sa"] else r["name"].split(" — ")[-1])}</span>{hours}</a>')
        lv_num, _, lv_name = lv.partition(" ")
        route_html += (f'<div class="lvl"><div class="lvname"><b>{E(lv_num)}</b><span>{E(lv_name)}</span></div>'
                       f'<div class="track">{stops}</div></div>')
    who_html = "".join(
        f'<button type="button" class="who" data-k="{k}" aria-pressed="false"><b>{E(g["who"])}</b>'
        f'<span>{E(g["start"])}</span></button>' for k, g in enumerate(group_data))

    # ---------- exams page ----------
    weights, rule = parse_weights(overview_text)
    wbars = ""
    for w in weights:
        pct = int(re.sub(r"\D", "", w[1]) or 0)
        wbars += (f'<div class="bar"><span class="bl">{re.sub(r"<[^>]+>", "", Renderer(lambda t: ("missing", t)).inline(w[0]))}</span>'
                  f'<span class="bt"><span style="width:{pct}%"></span></span><b>{pct}%</b>'
                  f'<small>{E(re.sub(r"[*`]", "", w[2]))}</small></div>')
    quiz_cards = ""
    for r in route:
        if r["sa"] or not r["id"].startswith("m"):
            continue
        mt = meta[r["id"]]
        qh = next((h for lv, h, t in mt["headings"] if "Check Your Understanding" in t), None)
        if not qh:
            continue
        code, name = titles[r["id"]]
        quiz_cards += (f'<a class="qcard" href="#{r["id"]}" data-sec="{E(qh)}"><b>{E(code)}</b>'
                       f'<span>{E(name)}</span><i>{mt["quiz"]} ข้อ</i></a>')
    sa_cards = ""
    sa_rows = [split_row(l) for l in files["sa"].read_text(encoding="utf-8").splitlines() if l.startswith("| [SA")]
    for c in sa_rows:
        sid = re.search(r"\[(SA\d)\]", c[0]).group(1).lower()
        sa_cards += (f'<a class="sacard" href="#{sid}"><b>{sid.upper()}</b><span>{Renderer(lambda t: ("missing", t)).inline(c[2])}</span>'
                     f'<small>หลังจบ {E(c[1])} · {E(c[3])} · {E(c[4])}</small><small>ตรวจด้วย {E(re.sub(r"[*]", "", c[5]))}</small></a>')
    m22 = files["m22"].read_text(encoding="utf-8")
    fe = re.search(r"^## 📖 3\. Final Exam.*?\n(.*?)(?=^## )", m22, re.M | re.S)
    fe_head = next(h for lv, h, t in meta["m22"]["headings"] if "Final Exam" in t)
    fe_title = next(t for lv, h, t in meta["m22"]["headings"] if "Final Exam" in t)
    fe_html = Renderer(make_resolver(files["m22"], ids_by_path, "m22"), page_id="exam-fe").blocks(
        fe.group(1).splitlines()) if fe else ""
    rule_html = Renderer(make_resolver(files["overview"], ids_by_path, "overview")).inline(rule)

    fmt = re.search(r"^## 4\..*?\n(.*?)(?=^## )", overview_text, re.M | re.S).group(1)
    steps = re.findall(r"^(\d)\. \*\*\S+ ([^*]+)\*\* — (.+)$", fmt, re.M)
    fmt_html = "".join(f"<div><b>{n}</b><strong>{E(t)}</strong><span>{Renderer(lambda x: ('missing', x)).inline(d)}</span></div>"
                       for n, t, d in steps)
    if len(steps) != 7:
        raise SystemExit(f"expected 7 module parts in overview §4, found {len(steps)}")

    page = TEMPLATE.read_text(encoding="utf-8")
    # Sum of the per-module hours in the §3 table (core modules only: no supplements, no assessments).
    # 158 h — the same figure the §3 heading states since CL-037.
    total_hours = sum(int(r["hours"]) for r in route if r["hours"].isdigit() and not r["supp"] and not r["sa"])
    n_modules = sum(1 for r in route if not r["sa"] and r["id"].startswith("m") and not r["supp"])
    n_labs = sum(sum(1 for h in meta[i]["headings"] if h[0] == 2 and h[2].startswith("🧪")) for i in titles if i[0] == "m")
    n_quiz = sum(meta[i]["quiz"] for i in titles if i[0] == "m")
    reps = {
        "{{NAV}}": nav, "{{FORMAT}}": fmt_html, "{{ROUTE}}": route_html, "{{WHO}}": who_html,
        "{{GROUPS}}": json.dumps(group_data, ensure_ascii=False).replace("</", "<\\/"),
        "{{PAGES}}": "\n".join(arts), "{{WEIGHTS}}": wbars, "{{RULE}}": rule_html,
        "{{QUIZ}}": quiz_cards, "{{SA}}": sa_cards, "{{FE}}": fe_html,
        "{{FE_LINK}}": f'<a href="#m22" data-sec="{E(fe_head)}">{E(fe_title)}</a>',
        "{{HOURS}}": str(total_hours), "{{MODULES}}": str(n_modules), "{{LABS}}": str(n_labs),
        "{{NQUIZ}}": str(n_quiz),
        "{{HANDBOOKS}}": "".join(f'<a class="card" href="handbook/{fn}"><b>{E(t)}</b><span>{E(d)}</span></a>'
                                 for fn, t, d in HANDBOOKS), "{{TRACK}}": str(sum(1 for i in titles if (i[0] == "m" and i != "modules") or (track_of(i) and "-" in i))),
    }
    for k, v in reps.items():
        page = page.replace(k, v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", page)
    if left:
        raise SystemExit(f"unfilled placeholders: {left}")
    return page, files, route, n_labs, n_quiz


def check(page):
    """Problems a reader would hit: links to pages or sections that do not exist, Markdown left
    unconverted outside code, and tags that do not nest. Returns a list of strings."""
    import html.parser
    problems = []
    pages = set(re.findall(r'<(?:article|section) id="([^"]+)"', page))
    ids = {html.unescape(i) for i in re.findall(r'id="([^"]+)"', page)}
    for target in sorted(set(re.findall(r'href="#([^"]*)"', page)) - pages):
        problems.append(f"link to a page that is not on the site: #{target}")
    for target in sorted(set(re.findall(r'href="(handbook/[^"#]+)', page))):
        if not (DOCS / "site" / target).exists():
            problems.append(f"link to a handbook copy that is missing (run sanitize_handbooks.py): {target}")
    for target, anchor in sorted(set(re.findall(r'href="(handbook/[^"#]+)#([^"]+)"', page))):
        copy = DOCS / "site" / target
        if copy.exists() and f'id="{anchor}"' not in copy.read_text(encoding="utf-8"):
            problems.append(f"link to a handbook chapter that does not exist: {target}#{anchor}")
    for pid, sec in re.findall(r'href="#([^"]+)" data-sec="([^"]+)"', page):
        if f"{pid}__{html.unescape(sec)}" not in ids:
            problems.append(f"link to a missing section: #{pid} -> {html.unescape(sec)}")
    text = re.sub(r"<pre>.*?</pre>|<code>.*?</code>", "", page, flags=re.S)
    for name, pat in (("**", r"\*\*"), ("](", r"\]\("), ("```", r"```")):
        n = len(re.findall(pat, text))
        if n:
            problems.append(f"unconverted Markdown {name!r} x{n}")

    class Nest(html.parser.HTMLParser):
        def __init__(self):
            super().__init__()
            self.stack, self.bad = [], []

        def handle_starttag(self, tag, attrs):
            if tag not in ("meta", "link", "br", "hr", "input", "img"):
                self.stack.append(tag)

        def handle_endtag(self, tag):
            if self.stack and self.stack[-1] == tag:
                self.stack.pop()
            else:
                self.bad.append(f"</{tag}> at line {self.getpos()[0]}")

    nest = Nest()
    nest.feed(page)
    problems += [f"tag does not nest: {b}" for b in nest.bad[:10]]
    return problems


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()
    page, files, route, n_labs, n_quiz = build()
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    problems = check(page)
    print(f"{len(files)} pages ({sum(1 for r in route if not r['sa'])} route stops, "
          f"{sum(1 for r in route if r['sa'])} assessments) · {n_labs} labs · {n_quiz} quiz questions · "
          f"{len(page.encode('utf-8')) // 1024} KB -> {out}")
    for p in problems:
        print("  PROBLEM", p)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

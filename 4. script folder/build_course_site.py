"""Build the learner website of the whole course → docs/site/index.html (one file, works offline).

Usage (from the repo root):
    python "4. script folder/build_course_site.py"             # writes docs/site/index.html
    python "4. script folder/build_course_site.py" --out x.html
    python "4. script folder/build_course_site.py" --check     # only validate the curriculum data

Pages: knowledge map, 7 skill tracks, every lesson, exercises, lesson series, assessments, cheat
sheets, templates, both Robot handbooks (one page per chapter), "my skills", source library, flashcards made from the quizzes and the glossary, source status.
Data: docs/curriculum/course.toml (tracks, assessments, big projects) and docs/curriculum/<track>.toml
(module cards); the fields are explained in docs/curriculum/README.md. Lessons stay in docs/*.md, and
references in "2. reference folder/references.md". Fails on wrong data, dead links, or a page that lost
text from its Markdown file. Python 3.11+ (tomllib), standard library only.
"""
import argparse
import html
import json
import pathlib
import re
import sys
import tomllib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from site_pages import (CORE, EXTRA, GROUP_MODULES, SERIES, check as check_html, collect,  # noqa: E402
                        lost_text, make_resolver, parse_groups, parse_route, parse_weights, strip_footer)
from handbook_pages import BOOKS, link_workbook, lost as lost_chapter, page_ids, read_book  # noqa: E402
from mdsite import Renderer, split_row  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
GLOSSARY = ROOT / "3. asset folder" / "glossary.md"
DATA = ROOT / "docs" / "curriculum"
REFS = ROOT / "2. reference folder" / "references.md"
OUT = ROOT / "docs" / "site" / "index.html"
TEMPLATE = pathlib.Path(__file__).resolve().parent / "templates" / "course_site.html"
E = html.escape

KINDS = {"coding": "เขียนโค้ด", "design": "ออกแบบ", "analysis": "วิเคราะห์", "infra": "ระบบ"}
LEVELS = {"start": "อ่านก่อน", "core": "ใช้ทำ lab", "deep": "อ่านลึก"}
REF_KINDS = {"Standards & syllabi": "มาตรฐานและ syllabus", "Official tool documentation": "เอกสารทางการ",
             "Books": "หนังสือ", "Academic / industry research & expert articles": "งานวิจัยและบทความ"}
EMOJI = re.compile(r"^[^\w<&(\[]+")
NOT_OPENED = re.compile(r"search summary|not opened|secondary sources|via REF-|URL in course")   # checked, original not read
MODULE_KEYS = {"id", "prereqs", "why", "resources", "gaps", "lab", "handbook"}
LAB_KEYS = {"id", "kind", "stack", "deliverable"}


# ---------- sources ----------
def module_code(stem):
    return stem.split("-")[0]


def expand(text, levels):
    """Prerequisite words of a lesson header -> set of module codes."""
    if "ไม่มี" in text:
        return set()
    if "ทุกโมดูล" in text:
        return {c for lv in levels.values() for c in lv}
    out = set()
    for n in re.findall(r"Level (\d)", text):
        out |= set(levels[int(n)])
    for a, b in re.findall(r"M(\d\d)[–-]M(\d\d)", text):
        out |= {f"M{n:02d}" for n in range(int(a), int(b) + 1)}
    return out | set(re.findall(r"M\d\d[a-z]?", text))


def read_modules(files):
    mods, raw = {}, {}
    for pid, path in files.items():
        if not re.fullmatch(r"m\d\d[a-z]?", pid):
            continue
        text = path.read_text(encoding="utf-8")
        code = module_code(path.stem)
        name = re.search(r"^# \S+ [—-] (.+)$", text, re.M).group(1)
        head = re.search(r"^> (.*Level.*)$", text, re.M).group(1)
        hours = re.search(r"⏱ (\d+)", head)
        labs = []
        for i, title in re.findall(r"^## 🧪 Lab (\S+) — (.+)$", text, re.M):
            m = re.search(r" \(([^()]*?)(\d+) นาที([^()]*)\)$", title)      # "(Exploratory tour, 45 นาที, กลุ่ม)"
            extra = " ".join(x.strip(" ,") for x in (m.group(1), m.group(3)) if x.strip(" ,")) if m else ""
            labs.append({"id": i, "title": title[:m.start()] if m else title, "min": int(m.group(2)) if m else 0,
                         "extra": extra.replace("optional", "ไม่บังคับ")})
        mods[code] = {"id": pid, "code": code, "name": name.replace("`", ""), "title": name, "level": int(re.search(r"Level (\d)", head).group(1)),
                      "hours": int(hours.group(1)) if hours else 0, "labs": labs, "path": path, "text": text}
        rest = [x for x in head.split(" · ") if not re.search(r"\*\*Level|^⏱|Prerequisite:|Foundations\*\*|Tools\*\*|Engineering\*\*|Expert\*\*", x)]
        mods[code]["rest"] = " · ".join(rest)
        pre = re.search(r"Prerequisite: ([^·]+)", head)
        raw[code] = pre.group(1).strip() if pre else "ไม่มี"
    levels = {}
    for c, m in mods.items():
        levels.setdefault(m["level"], []).append(c)
    for c, m in mods.items():
        m["pre_all"] = expand(raw[c], levels) - {c}
    return mods


def read_refs():
    """references.md rows by id. Project inputs and the not-found list are not references."""
    refs, kind = {}, None
    for line in REFS.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            kind = REF_KINDS.get(line[3:].strip())
        elif kind and re.match(r"\| REF-\d+ ", line):
            c = split_row(line)
            title = re.sub(r"[*`]", "", c[1]).strip()
            title = re.sub(r"\s*\([^()]{40,}\)$", "", title)        # drop long working notes
            title = re.sub(r" as summarised in .*$", "", title)
            url = re.search(r"https?://[^\s·)]+", c[3])
            status = re.match(r"(partially verified|verified|superseded|candidate)", c[5])
            date = re.search(r"\d{4}-\d\d-\d\d", c[5])
            used = []
            for a, b, s in re.findall(r"(?<![\w-])M(\d\d)(?:[–-]M(\d\d))?(b)?", c[4]):
                used += [f"M{n:02d}{s}" for n in range(int(a), int(b or a) + 1)]
            refs[c[0]] = {"id": c[0], "title": title, "kind": kind, "url": url.group(0) if url else "",
                          "status": status.group(1) if status else "candidate",
                          "opened": "(direct" in c[5] or not NOT_OPENED.search(c[5]), "date": date.group(0) if date else "",
                          "used": used}
    return refs


def read_data():
    course = tomllib.loads((DATA / "course.toml").read_text(encoding="utf-8"))
    tracks = {}
    for t in course["track"]:
        f = DATA / f"{t['id']}.toml"
        if f.exists():
            tracks[t["id"]] = tomllib.loads(f.read_text(encoding="utf-8"))
    return course, tracks


# ---------- rules ----------
def ancestors(code, pre):
    seen, todo = set(), list(pre[code])
    while todo:
        c = todo.pop()
        if c not in seen:
            seen.add(c)
            todo += pre.get(c, [])
    return seen


def reduce_edges(pre):
    """Drop a prerequisite that another prerequisite already needs (M01 when M02 is listed)."""
    return {c: sorted(p for p in ps if not any(p in ancestors(q, pre) for q in ps if q != p))
            for c, ps in pre.items()}


def validate(course, tracks, mods, refs, pages):
    """Every rule of docs/curriculum/README.md. Returns a list of problems in plain words."""
    bad, texts = [], {}
    bad += [f"{t['id']}.toml does not exist" for t in course["track"] if t["id"] not in tracks]
    bad += [f"{t['id']}: extra page {p!r} does not exist" for t in course["track"] for p in t.get("extras", []) if p not in pages]
    bad += [f"{t['id']}: unknown series {s!r}" for t in course["track"] for s in t.get("series", []) if s not in pages]
    chapters = [p for p in pages if p.split("-")[0] in BOOKS and "-" in p]
    linked = [p for data in tracks.values() for m in data["module"] for p in m.get("handbook", [])]
    bad += [f"handbook chapter {p} is listed in {linked.count(p)} lessons, expected 1" for p in chapters if linked.count(p) != 1]
    bad += [f"handbook chapter {p!r} does not exist" for p in linked if p not in chapters]
    known = {t["id"] for t in course["track"]} | {"course"}
    bad += [f"{f.name} belongs to no track in course.toml" for f in DATA.glob("*.toml") if f.stem not in known]
    placed = [c for t in course["track"] for c in t["modules"]]
    for c in mods:
        if placed.count(c) != 1:
            bad.append(f"course.toml: {c} is in {placed.count(c)} tracks, expected 1")
    bad += [f"course.toml: unknown module {c}" for c in placed if c not in mods]
    pre = {c: m["pre_all"] for c, m in mods.items()}
    for c, ps in pre.items():
        bad += [f"{c}: prerequisite {p} does not exist" for p in ps if p not in mods]
        if c in ancestors(c, pre):
            bad.append(f"{c}: prerequisites form a loop")
    for s in course["milestone"]:
        bad += [f"{s['id']}: unknown module {p}" for p in s["prereqs"] if p not in mods]
        if s.get("page") not in pages:
            bad.append(f"{s['id']}: page {s.get('page')!r} does not exist")
        if s.get("kind") not in ("assessment", "capstone"):
            bad.append(f"{s['id']}: kind must be assessment or capstone")
    for tid, data in tracks.items():
        want = next(t["modules"] for t in course["track"] if t["id"] == tid)
        have = [m["id"] for m in data["module"]]
        if have != want:
            bad.append(f"{tid}.toml: modules {have}, but course.toml lists {want}")
        if data.get("track") != tid or not data.get("intro"):
            bad.append(f"{tid}.toml: needs track = {tid!r} and an intro")
        for m in data["module"]:
            c = m["id"]
            if c not in mods:
                continue
            if set(m["prereqs"]) != pre[c]:
                bad.append(f"{c}: prereqs {m['prereqs']} differ from the lesson header {sorted(pre[c])}")
            bad += [f"{c}: unknown field {k!r}" for k in set(m) - MODULE_KEYS]
            if not 60 <= len(m.get("why", "")) <= 260:
                bad.append(f"{c}: 'why' has {len(m.get('why', ''))} characters, expected 60-260")
            labs = [l["id"] for l in m.get("lab", [])]
            real = [l["id"] for l in mods[c]["labs"]]
            if labs != real:
                bad.append(f"{c}: labs {labs}, but the lesson has {real}")
            for l in m.get("lab", []):
                bad += [f"Lab {l['id']}: unknown field {k!r}" for k in set(l) - LAB_KEYS]
                d = l.get("deliverable", "")
                if d and texts.setdefault(d, l["id"]) != l["id"]:
                    bad.append(f"Lab {l['id']}: same deliverable as Lab {texts[d]}")
                if not d or not l.get("stack"):
                    bad.append(f"Lab {l['id']}: needs 'deliverable' and 'stack'")
                if l.get("kind") not in KINDS:
                    bad.append(f"Lab {l['id']}: kind {l.get('kind')!r} is not one of {list(KINDS)}")
            if len(m["resources"]) < 2 and not m.get("gaps"):
                bad.append(f"{c}: fewer than 2 resources and no stated gap")
            if len(m["resources"]) > 5:
                bad.append(f"{c}: {len(m['resources'])} resources, at most 5")
            if len({r["ref"] for r in m["resources"]}) != len(m["resources"]):
                bad.append(f"{c}: a resource is listed twice")
            for r in m["resources"]:
                ref = refs.get(r["ref"])
                if not ref:
                    bad.append(f"{c}: {r['ref']} is not in references.md")
                elif ref["status"] in ("superseded", "candidate"):
                    bad.append(f"{c}: {r['ref']} is {ref['status']}, only read sources can be recommended")
                elif not ref["opened"]:
                    bad.append(f"{c}: {r['ref']} was checked without opening the original, move it to 'gaps'")
                if not r.get("note"):
                    bad.append(f"{c}: {r['ref']} has no note")
                if r.get("level") not in LEVELS:
                    bad.append(f"{c}: {r['ref']} level {r.get('level')!r} is not one of {list(LEVELS)}")
    return bad


# ---------- lesson ----------
def quiz_cards(code, text, rend):
    """Question and answer pairs of the end-of-lesson quiz."""
    m = re.search(r"^## ✅ Check Your Understanding\n(.*?)<details>.*?</summary>\n(.*?)</details>", text, re.M | re.S)
    if not m:
        return []
    q, a = (re.findall(r"^\d+\. (.+)$", part, re.M) for part in m.groups())
    if len(q) != len(a):
        raise SystemExit(f"{code}: {len(q)} quiz questions but {len(a)} answers")
    return [{"m": code, "q": rend.inline(x), "a": rend.inline(y)} for x, y in zip(q, a)]


def glossary_cards(mods):
    """Terms of the glossary that belong to a module (rows for 'Ch n' or every module are left out)."""
    cards = []
    for line in GLOSSARY.read_text(encoding="utf-8").splitlines():
        c = split_row(line) if line.startswith("| ") else []
        m = re.match(r"M\d\d[a-z]?", c[3]) if len(c) == 4 else None
        if m and c[2]:
            if m.group(0) not in mods:
                raise SystemExit(f"glossary: {c[0]} names a module that does not exist: {m.group(0)}")
            text = Renderer(lambda t: ("missing", t)).inline(re.sub(r" \(REF-\d+\)$", "", c[2]))
            cards.append({"m": m.group(0), "q": E(c[0]), "a": text, "term": 1})
    return cards


def lab_card(lab, info):
    stack = "".join(f"<li>{E(s)}</li>" for s in info["stack"])
    mins = (f" · {lab['min']} นาที" if lab["min"] else "") + (f" · {E(lab['extra'])}" if lab["extra"] else "")
    return (f'<div class="labmeta"><p class="kind">{KINDS[info["kind"]]}{mins}</p><ul class="tags">{stack}</ul>'
            f'<p><strong>สิ่งที่ต้องส่ง</strong> {E(info["deliverable"])}</p>'
            f'<label class="tickbox"><input type="checkbox" id="lab-{lab["id"].replace(".", "-")}" '
            f'data-lab="{lab["id"]}"> ทำ lab นี้เสร็จแล้ว</label></div>')


def resource_list(m, refs):
    items = ""
    for r in m["resources"]:
        ref = refs[r["ref"]]
        t = f'<a href="{E(ref["url"])}" rel="noopener">{E(ref["title"])}</a>' if ref["url"] else E(ref["title"])
        items += (f'<li><span class="lv">{LEVELS[r["level"]]}</span><div><b>{t}</b><p>{E(r["note"])}</p>'
                  f'<small>{E(ref["kind"])} · เปิดอ่านล่าสุด {ref["date"]}</small></div></li>')
    gaps = "".join(f'<p class="gap"><b>ยังขาด</b> {E(g)}</p>' for g in m.get("gaps", []))
    return f'<ul class="res">{items}</ul>{gaps}'


def chip(code, mods):
    m = mods[code]
    return f'<a class="mchip" href="#{m["id"]}" data-state="{code}"><b>{code}</b> {E(m["name"])}</a>'


def tidy(body):
    """Emoji in headings and the rules between sections stay in the source only."""
    return re.sub(r"(<h[2-4] id=\"[^\"]*\">)[^\w<&(]+", r"\1", body).replace("<hr>", "")


def toc(pid, rend, extra=()):
    links = [(h, rend.inline(EMOJI.sub("", x))) for lv, h, x in rend.headings if lv == 2] + list(extra)
    if len(links) < 2:
        return ""
    return ('<details class="toc" open><summary>ในหน้านี้</summary><nav>'
            + "".join(f'<a href="#{pid}" data-sec="{E(h)}">{x}</a>' for h, x in links) + "</nav></details>")


def pager(pid, seq, titles):
    if pid not in seq:
        return ""
    k = seq.index(pid)
    return '<nav class="pager">' + "".join(
        f'<a class="{cls}" href="#{seq[j]}"><small>{w}</small>{E(titles[seq[j]])}</a>'
        for cls, w, j in (("prev", "ก่อนหน้า", k - 1), ("next", "ถัดไป", k + 1)) if 0 <= j < len(seq)) + "</nav>"


def search_index(rend):
    return [[h, re.sub(r"[`*]", "", EMOJI.sub("", x))] for lv, h, x in rend.headings if lv in (2, 3)]


def read_doc(path):
    """A supplementary page: title, lead (the quote under the title) and the other lines."""
    lines = path.read_text(encoding="utf-8").splitlines()
    k = next(i for i, l in enumerate(lines) if l.startswith("# "))
    h1, body = re.sub(r"^[^\w<]+", "", lines[k][2:].strip()), lines[k + 1:]
    while body and not body[0].strip():
        body.pop(0)
    lead = []
    while body and body[0].startswith(">"):
        lead.append(body.pop(0)[1:].strip())
    m = re.match(r"(SA\d|\d\d) [—·-] (.*)", h1)
    code, name = m.groups() if m else ("", h1)
    return code, name, " ".join(x for x in lead if x), strip_footer(body)


def doc_page(pid, path, ids, titles, seq):
    code, name, lead, lines = read_doc(path)
    series = next((s for s in SERIES.values() if pid == s[0] or pid.startswith(s[0] + "-")), None)
    num = pid[4:] if pid.startswith("vhw-") else ""
    rend = Renderer(make_resolver(path, ids, pid), page_id=pid,
                    checks_cmd=f"python tools/vhw_check.py {num}" if num and num not in ("00", "01") else None)
    lead = rend.inline(lead)
    body = tidy(rend.blocks(lines))
    if series and pid != series[0]:
        crumb = f'<a href="#{series[0]}">{E(series[1])}</a>'
    elif pid in ("overview", "modules"):
        crumb = '<a href="#contents">สารบัญ</a>'
    else:
        crumb = '<a href="#exams">ฝึกและสอบ</a>'
    done = (f'<div class="finish"><label class="tickbox big"><input type="checkbox" id="done-{pid}" data-done="{pid}"> '
            f'เรียนบทนี้จบแล้ว</label></div>') if series and pid != series[0] else ""
    bar = (f'<div class="meter" data-meter="{pid}"><i></i></div><p class="mtext" data-mtext="{pid}"></p>'
           if series and pid == series[0] else "")
    side = toc(pid, rend)
    page = (f'<article id="{pid}" class="page" hidden><header class="band lhead"><p class="crumb">{crumb}</p>'
            f'<h1>{f"<span class=code>{code}</span> " if code else ""}{rend.inline(name)}</h1>'
            + (f'<div class="why">{lead}</div>' if lead else "") + bar + "</header>"
            f'<div class="band read{"" if side else " solo"}">{side}<div class="body">{body}{done}{pager(pid, seq, titles)}</div></div></article>')
    return page, search_index(rend)


class Heads:
    """Headings of a handbook chapter in the shape that toc() and search_index() read."""
    def __init__(self, heads):
        self.headings = heads

    def inline(self, text):
        return E(text)


def chapter_list(prefix, book, names):
    """The contents of one handbook, by part."""
    out = ""
    for label, ids in BOOKS[prefix]["parts"]:
        rows = "".join(f'<li data-page="{prefix}-{i}"><a href="#{prefix}-{i}">'
                       f'{f"<b class=code>{E(names[f"{prefix}-{i}"][0])}</b> " if names[f"{prefix}-{i}"][0] else ""}{E(names[f"{prefix}-{i}"][1])}</a></li>'
                       for i in ids.split())
        about = book["about"].get(label.split(" · ")[0], "")
        out += f'<div><h3>{E(label)}</h3>{f"<small>{E(about)}</small>" if about else ""}<ul>{rows}</ul></div>'
    return f'<div class="tree toclist">{out}</div>'


def handbook(prefix, names, titles, uses, exercises, lesson_of, mods):
    """All pages of one handbook -> html, {page id: search entries}, {page id: search words}, problems."""
    book, info = read_book(prefix), BOOKS[prefix]
    seq = [f"{prefix}-{c}" for c in book["chapters"]]
    front = ('<h2 id="{0}__about">เกี่ยวกับเล่มนี้</h2><p>คู่มือเล่มนี้เขียนจากการทำงานจริง ข้อความเหมือนต้นฉบับทุกบท '
             'ส่วนชื่อระบบ หน้าจอ เมนู และรหัสเป็นชื่อสมมติ (CoreApp, Payee, 9000xx) เวลาฝึกให้ใช้ ShopLab หรือ LoanLab ของคอร์ส</p>'
             '<p>ตัวอย่างในเล่มใช้ SeleniumLibrary ส่วนบทเรียน M11 ใช้ Browser library หลักคิดเหมือนกัน แต่ชื่อ keyword ต่างกัน '
             '<a href="#rsb" data-sec="ใช้คู่กับคู่มือช่าง">ดูตารางเทียบ</a></p>{1}'
             '<p><a href="handbook/{2}">เปิดทั้งเล่มในหน้าเดียว</a> เหมาะกับการพิมพ์</p>').format(prefix, book["front"], info["file"])
    pages = (f'<article id="{prefix}" class="page" hidden><header class="band lhead"><p class="crumb"><a href="#track-robot">สาย Robot Framework</a></p>'
             f'<h1>{E(info["name"])}</h1><p class="motto">{book["motto"]}</p><div class="why"><p>{book["lede"]}</p></div>'
             f'<div class="meter" data-meter="{prefix}"><i></i></div><p class="mtext" data-mtext="{prefix}"></p></header>'
             f'<div class="band sec" style="padding-top:0">{chapter_list(prefix, book, names)}</div>'
             f'<div class="band read solo"><div class="body hb">{front}</div></div></article>')
    index, keys, bad = {prefix: []}, {}, []
    miss = lost_chapter(book["front_source"], pages) or lost_chapter(book["lede"], pages) or lost_chapter(book["motto"], pages)
    if miss:
        bad.append((prefix, miss))
    for cid, c in book["chapters"].items():
        pid = f"{prefix}-{cid}"
        rend = Heads([(lv, h, x) for lv, h, x in c["heads"]])
        extra, more = [], ""
        drills = [(f'#workbook" data-sec="{E(exercises[x][0])}', exercises[x][1]) for x in uses.get(pid, [])]
        if drills:
            more = f'<h2 id="{pid}__practice">ฝึกต่อใน Workbook</h2><ul class="plain links">' + "".join(
                f'<li><a href="{h}">{E(x)}</a></li>' for h, x in drills) + "</ul>"
            extra = [("practice", "ฝึกต่อใน Workbook")]
        side = toc(pid, rend, extra)
        m = mods[lesson_of[pid]]
        page = (f'<article id="{pid}" class="page" hidden><header class="band lhead"><p class="crumb"><a href="#{prefix}">{E(info["name"])}</a>'
                f' · ใช้คู่กับ <a href="#{m["id"]}">{m["code"]}</a></p>'
                f'<h1>{f"<span class=code>{E(c["num"])}</span> " if c["num"] else ""}{c["title"]}</h1><p class="why">{c["sub"]}</p></header>'
                f'<div class="band read{"" if side else " solo"}">{side}<div class="body hb">{c["body"]}{more}'
                f'<div class="finish"><label class="tickbox big"><input type="checkbox" id="done-{pid}" data-done="{pid}"> อ่านบทนี้จบแล้ว</label></div>'
                f'{pager(pid, seq, titles)}</div></div></article>')
        src = c["source"][c["source"].index("</h2>"):]
        miss = lost_chapter(src[src.index("</div></div>"):], page) or lost_chapter(c["title"], page) or lost_chapter(c["sub"], page)
        if miss:
            bad.append((pid, miss))
        pages += page
        index[pid], keys[pid] = search_index(rend), c["keys"]
    return pages, index, keys, bad


def lesson(c, info, mods, refs, ids, after, seq, titles, practice, terms, names):
    m = mods[c]
    pid = m["id"]
    rend = Renderer(make_resolver(m["path"], ids, pid), page_id=pid)
    lines = m["text"].splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("> ") and "Level" in l) + 1
    intro = rend.inline(m["rest"])
    body = rend.blocks(lines[start:])
    for lab in m["labs"]:
        card = lab_card(lab, next(l for l in info["lab"] if l["id"] == lab["id"]))
        body, n = re.subn(rf"(<h2 id=\"[^\"]*\">🧪 Lab {re.escape(lab['id'])} .*?</h2>)", lambda k: k.group(1) + card, body)
        if n != 1:
            raise SystemExit(f"Lab {lab['id']}: heading found {n} times in the lesson")
    body = tidy(body)
    extra = [("sources", "แหล่งเรียนต่อ")]
    if info.get("handbook"):
        groups = "".join(f'<h3>{E(b["name"])}</h3><ul class="plain links chap">' + "".join(
            f'<li data-page="{p}"><a href="#{p}">{f"<b class=code>{E(names[p][0])}</b> " if names[p][0] else ""}{E(names[p][1])}</a></li>'
            for p in info["handbook"] if p.startswith(k + "-")) + "</ul>" for k, b in BOOKS.items())
        body += f'<h2 id="{pid}__handbook">อ่านละเอียดในคู่มือช่าง</h2><p>บทที่ตรงกับเรื่องของ {c} อ่านต่อในเว็บนี้ได้เลย</p>{groups}'
        extra.insert(0, ("handbook", "อ่านละเอียดในคู่มือช่าง"))
    if practice:
        body += f'<h2 id="{pid}__practice">ฝึกต่อจากบทนี้</h2>{link_list(practice)}'
        extra.insert(-1, ("practice", "ฝึกต่อจากบทนี้"))
    pre = "".join(chip(p, mods) for p in info["prereqs"]) if len(info["prereqs"]) < 8 else "<span>ทุกบทก่อนหน้า</span>"
    nxt = "".join(chip(p, mods) for p in after[c]) or "<span>บทสุดท้ายของเส้นทาง</span>"
    cards = quiz_cards(c, m["text"], rend) + [t for t in terms if t["m"] == c]
    review = (f'<a class="btn ghost" href="#cards" data-go="{c}">ทบทวนด้วย flashcard {len(cards)} ใบ</a>' if cards else "")
    page = (
        f'<article id="{pid}" class="page" hidden><header class="band lhead"><p class="crumb"><a href="#track-{info["track"]}">'
        f'สาย {E(info["track_name"])}</a> · Level {m["level"]} · {m["hours"]} ชั่วโมง' + (f' · {len(m["labs"])} lab' if m["labs"] else "") + "</p>"
        f'<h1><span class="code">{c}</span> {rend.inline(m["title"])}</h1><p class="why">{E(info["why"])}</p>'
        + (f'<p class="facts">{intro}</p>' if intro else "") +
        f'<div class="flowrow"><div><h2>ต้องผ่านก่อน</h2>{pre or "<span>เริ่มได้เลย</span>"}</div><div><h2>เปิดทางไป</h2>{nxt}</div></div></header>'
        f'<div class="band read">{toc(pid, rend, extra)}'
        f'<div class="body">{body}<h2 id="{pid}__sources">แหล่งเรียนต่อ</h2>{resource_list(info, refs)}'
        f'<div class="finish"><label class="tickbox big"><input type="checkbox" id="done-{pid}" data-done="{pid}"> '
        f'เรียนบทนี้จบแล้ว</label>{review}</div>{pager(pid, seq, titles)}</div></div></article>')
    return page, cards, search_index(rend)


# 3D pages made by build_flow_pages.py; they sit beside index.html, so the links are relative file names.
FLOWS = [("file-flow.html", "เส้นทางไฟล์ 3 มิติ", "ดูไฟล์วิ่งทีละขั้น ตั้งแต่รัน test อัปโหลด CSV จนถึง push ขึ้น GitHub"),
         ("robot-files.html", "ไฟล์ของ Robot Framework 3 มิติ", "ไฟล์ไหนทำอะไร ใคร import ใคร และส่งไฟล์เข้าแอปอย่างไร")]
FLOW_IN_LESSON = {
    "m09": [("file-flow.html#playwright", "ดู Playwright ทำงานแบบ 3 มิติ", "test login หนึ่งตัวผ่านไฟล์ไหนบ้าง")],
    "m11": [("robot-files.html#load", "ดู Robot อ่านไฟล์แบบ 3 มิติ", "Robot เปิดไฟล์ไหนก่อน และแต่ละไฟล์ทำอะไร")],
    "m12": [("robot-files.html#upload-api", "ดูการส่งไฟล์ด้วย Robot แบบ 3 มิติ", "ส่ง CSV ผ่านหน้าเว็บและผ่าน API")],
    "m18": [("file-flow.html#github", "ดูเส้นทางจาก push ถึงรายงานแบบ 3 มิติ", "งานไหนใน CI เริ่มก่อน และรายงานไปอยู่ที่ไหน")]}


def link_list(items):
    """items: (href, title, note)"""
    return '<ul class="plain links">' + "".join(
        f'<li><a href="{E(h)}">{E(t)}</a>{f"<small>{E(n)}</small>" if n else ""}</li>' for h, t, n in items) + "</ul>"


def track_page(t, data, mods, refs, extras, shelf=""):
    cards = ""
    for info in data["module"]:
        m = mods[info["id"]]
        labs = "".join(
            f'<li><label class="tickbox"><input type="checkbox" id="t-lab-{l["id"].replace(".", "-")}" data-lab="{l["id"]}"> '
            f'<span><b>Lab {l["id"]}</b> {E(l["title"].replace("`", ""))}</span></label><p>{E(i["deliverable"])}</p></li>'
            for l, i in zip(m["labs"], info.get("lab", [])))
        pre = ("".join(chip(p, mods) for p in info["prereqs"]) if len(info["prereqs"]) < 8 else "ทุกบทก่อนหน้า") or "เริ่มได้เลย"
        right = (f'<section><h3>Lab และสิ่งที่ต้องส่ง</h3><ul class="labs">{labs}</ul></section>' if labs else
                 '<section><h3>สิ่งที่ต้องส่ง</h3><p>บทนี้เป็นโปรเจกต์จบ โจทย์และเกณฑ์ให้คะแนนอยู่ในบทเรียน</p></section>')
        cards += (
            f'<details class="mcard" data-state="{m["code"]}"><summary><span class="code">{m["code"]}</span>'
            f'<span class="t">{E(m["name"])}</span><span class="meta">{m["hours"]} ชั่วโมง{f" · {len(m["labs"])} lab" if labs else ""}</span></summary>'
            f'<div class="mc"><p class="why">{E(info["why"])}</p><p class="prow"><b>ต้องผ่านก่อน</b> {pre}</p>'
            f'<div class="cols"><section><h3>แหล่งเรียน</h3>{resource_list(info, refs)}</section>{right}</div>'
            f'<a class="btn" href="#{m["id"]}">อ่านบทเรียน {m["code"]}</a></div></details>')
    hours = sum(mods[c]["hours"] for c in t["modules"])
    nlab = sum(len(mods[c]["labs"]) for c in t["modules"])
    return (
        f'<section id="track-{t["id"]}" hidden><header class="band thead"><p class="crumb"><a href="#home">แผนที่คอร์ส</a></p>'
        f'<h1>สาย {E(t["name"])}</h1><p class="why">{E(data["intro"])}</p>'
        f'<p class="facts">{len(t["modules"])} บท · {hours} ชั่วโมง · {nlab} lab</p>'
        f'<div class="meter" data-meter="{t["id"]}"><i></i></div><p class="mtext" data-mtext="{t["id"]}"></p>'
        f'<div class="seg" role="group" aria-label="มุมมอง"><button type="button" data-view="cards" aria-pressed="true">อ่านรายบท</button>'
        f'<button type="button" data-view="path" aria-pressed="false">แผนที่ลำดับการเรียน</button></div></header>'
        f'<div class="band" data-panel="cards">{cards}</div>'
        f'<div class="band" data-panel="path" hidden><p class="hint">กดบทเพื่อดูว่าต้องผ่านอะไรมาก่อน และเปิดทางไปบทไหน</p>'
        f'<div class="graph" id="graph-{t["id"]}" data-track="{t["id"]}"></div><div class="inspect" id="inspect-{t["id"]}" aria-live="polite"></div></div>'
        + shelf
        + (f'<div class="band sec"><h2>ฝึกและสอบในสายนี้</h2>{link_list(extras)}</div>' if extras else "") + "</section>")


def exams_page(files, ids, mods, titles, overview):
    """Practice, lesson series, assessments, weights, quizzes and the final exam in one place."""
    def plain(text):
        return Renderer(lambda t: ("missing", t)).inline(text)

    series = "".join(f'<li><a href="#{p}">{E(name)}</a><span>{E(note)}</span><div class="meter" data-meter="{p}"><i></i></div>'
                     f'<small data-mtext="{p}"></small></li>' for p, name, note in (
                         ("rsb", "Robot Framework ทีละขั้น", "เริ่มจาก test แรก แล้วค่อยแบ่งไฟล์และโฟลเดอร์ ทำคู่กับ M11 และ M12"),
                         ("vhw", "Test Automation the (Very) Hard Way", "สร้าง framework เองด้วย Python ล้วน ทำหลังจบ M08")))
    drills = link_list([("#workbook", "Robot Framework Workbook", "49 แบบฝึก จากเริ่มต้นถึงระดับโปร"),
                        ("#assignments", "Robot Framework Assignments", "งานที่ให้คะแนน A1–A5 และ Capstone ของ LoanLab"),
                        ("#pw-ex", "แบบฝึก Playwright", "lab และไฟล์เริ่มต้นของฝั่ง Playwright"),
                        ("#exercises", "แบบฝึกทั้งหมดอยู่ที่ไหน", "หน้ารวมของทุกชุด"),
                        ("#robot-ex", "เส้นทาง 90 วันของ Robot Framework", "แผน 3 ช่วงพร้อมเกณฑ์ผ่าน")])
    helps = link_list(FLOWS + [(f"#{p}", b["name"], b["note"]) for p, b in BOOKS.items()]
                      + [(f"#{p}", titles[p], "") for p in sorted(files) if p.startswith("cs-")])
    forms = link_list([(f"#{p}", titles[p], "") for p in sorted(files) if p.startswith("tpl-")])
    sa = ""
    for row in files["sa"].read_text(encoding="utf-8").splitlines():
        if row.startswith("| [SA"):
            c = split_row(row)
            sid = re.search(r"\[(SA\d)\]", c[0]).group(1)
            sa += (f'<li><span class="code">{sid}</span><div><b><a href="#{sid.lower()}">{plain(c[2])}</a></b><br>'
                   f'<small>หลังจบ {E(c[1])} · {E(c[4])} · ตรวจด้วย {E(re.sub(r"[*]", "", c[5]))}</small></div><span>{E(c[3])}</span></li>')
    weights, rule = parse_weights(overview)
    bars = ""
    for w in weights:
        pct = int(re.sub(r"\D", "", w[1]) or 0)
        bars += (f'<li><span>{re.sub(r"<[^>]+>", "", plain(w[0]))}</span><em>{pct}%</em><div class="meter"><i style="width:{pct}%"></i></div>'
                 f'<small>{E(re.sub(r"[*`]", "", w[2]))}</small></li>')
    quiz, n_quiz = "", 0
    for c, m in mods.items():
        n = len(quiz_cards(c, m["text"], Renderer(lambda t: ("missing", t))))
        n_quiz += n
        if n:
            quiz += f'<a class="mchip" href="#{m["id"]}" data-sec="-check-your-understanding" data-state="{c}"><b>{c}</b> {n} ข้อ</a>'
    m22 = mods["M22"]["text"]
    final = re.search(r"^## 📖 3\. Final Exam.*?\n(.*?)(?=^## )", m22, re.M | re.S).group(1)
    final = Renderer(make_resolver(mods["M22"]["path"], ids, "m22"), page_id="exam-fe").blocks(
        [l for l in final.splitlines() if "ผู้สอน:" not in l]).replace("<hr>", "")
    rule = Renderer(make_resolver(files["overview"], ids, "overview")).inline(rule)
    sec = '<div class="band sec" style="padding-top:0"><h2>'
    return (
        '<section id="exams" hidden><div class="band sec"><h1>ฝึกและสอบ</h1><p class="why" style="margin-top:12px">งานที่ต้องลงมือทำทั้งหมดนอกจาก lab ในบทเรียน</p></div>'
        f'{sec}คอร์สเสริมแบบทำทีละขั้น</h2><ul class="tracks">{series}</ul></div>'
        f'{sec}แบบฝึก</h2>{drills}</div>'
        f'{sec}งานสอบปฏิบัติ</h2><p><a href="#sa">กติกาและวิธีตรวจ</a></p><ul class="ms">{sa}</ul></div>'
        f'{sec}แบบทดสอบท้ายบท</h2><p>รวม {n_quiz} ข้อ เฉลยเปิดดูได้ในแต่ละบท หรือทบทวนแบบ <a href="#cards">flashcard</a></p>{quiz}</div>'
        f'{sec}Final Exam</h2><div class="body">{final}</div></div>'
        f'{sec}น้ำหนักคะแนน</h2><ul class="bars narrow">{bars}</ul><p class="gap narrow">{rule}</p></div>'
        f'{sec}ตัวช่วยระหว่างทำ</h2>{helps}</div>{sec}แม่แบบเอกสาร</h2>{forms}</div></section>')


def contents_page(course, mods, titles, files, names):
    def rows(items):
        return "".join(f'<li{f" data-state={s}" if s else f" data-page={p}"}><a href="#{p}">{f"<b class=code>{E(c)}</b> " if c else ""}{E(n)}</a></li>' for p, c, n, s in items)

    groups = [(f"สาย {t['name']}", rows([(mods[c]["id"], c, mods[c]["name"], c) for c in t["modules"]])) for t in course["track"]]
    for prefix, name in SERIES.values():
        groups.append((name, rows([(p, "", titles[p], "") for p in sorted(files) if p == prefix or p.startswith(prefix + "-")])))
    for prefix, b in BOOKS.items():
        groups.append((b["name"], rows([(prefix, "", "หน้าแรกของเล่ม", "")] + [
            (p, names[p][0], names[p][1], "") for p in names if p.startswith(prefix + "-")])))
    groups.append(("ฝึกและสอบ", rows([(p, "", titles[p], "") for p in
                                     ("exercises", "workbook", "assignments", "robot-ex", "pw-ex", "sa", "sa1", "sa2", "sa3", "sa4")])))
    groups.append(("ตัวช่วยและแม่แบบ", rows([(p, "", titles[p], "") for p in sorted(files) if p[:3] in ("cs-", "tpl")])))
    groups.append(("หน้า 3 มิติ", "".join(f'<li><a href="{h}">{E(t)}</a></li>' for h, t, _ in FLOWS)))
    groups.append(("เกี่ยวกับคอร์ส", rows([(p, "", titles[p], "") for p in ("overview", "modules")])))
    body = "".join(f"<div><h3>{E(h)}</h3><ul>{r}</ul></div>" for h, r in groups)
    return ('<section id="contents" hidden><div class="band sec"><h1>สารบัญ</h1><div class="filters one"><input type="search" id="find" '
            'placeholder="ค้นหัวข้อในทุกหน้า เช่น XPath, fixture, PDPA" aria-label="ค้นหัวข้อในทุกหน้า"></div>'
            '<p class="hint" id="nfind" role="status"></p><ul class="plain links" id="hits"></ul>'
            f'<div class="tree toclist" id="allpages">{body}</div></div></section>')


# ---------- page ----------
def build():
    files, names = collect(), page_ids()
    mods, refs = read_modules(files), read_refs()
    course, tracks = read_data()
    bad = validate(course, tracks, mods, refs, list(files) + list(names))
    if bad:
        return None, bad, {}
    pre = reduce_edges({c: m["pre_all"] for c, m in mods.items()})
    after = {c: [d for d in pre if c in pre[d]] for c in mods}
    why = {m["id"]: m["why"] for data in tracks.values() for m in data["module"]}
    ids = {p.resolve(): pid for pid, p in files.items()}
    overview = files["overview"].read_text(encoding="utf-8")
    titles = {}
    for pid, path in files.items():
        code, name, _, _ = read_doc(path)
        titles[pid] = (f"{code} " if code else "") + re.sub(r" — <.+>$", "", name.replace("`", ""))
    titles |= {m["id"]: f"{c} {m['name']}" for c, m in mods.items()}
    titles |= {p: n if p in BOOKS else f"{'คู่มือช่าง' if p[:2] == 'hb' else 'Field Manual'} {c} {n}".replace("  ", " ") for p, (c, n) in names.items()}
    route = [ids[(ROOT / "docs" / r["target"]).resolve()] for r in parse_route(overview)]      # learning order of the course
    route = [p for p in route if re.fullmatch(r"m\d\d[a-z]?|sa\d", p)]
    if [p for p in route if p[0] == "m"] != [m["id"] for m in mods.values()]:
        raise SystemExit("the module table in 01-course-overview.md does not list every module in order")
    pages, deck, index, lost = "", [], {}, []
    terms = glossary_cards(mods)
    for data in tracks.values():              # a source recommended in a card counts as used there
        for m in data["module"]:
            for r in m["resources"]:
                if m["id"] not in refs[r["ref"]]["used"]:
                    refs[r["ref"]]["used"] = sorted(refs[r["ref"]]["used"] + [m["id"]])
    shelves = {}
    for t in course["track"]:
        for s in t.get("series", []):
            if s in BOOKS:
                name, rows = BOOKS[s]["name"], chapter_list(s, read_book(s), names)
            else:
                name = next(n for p, n in SERIES.values() if p == s)
                rows = '<div class="tree toclist"><ul>' + "".join(
                    f'<li data-page="{p}"><a href="#{p}">{E(titles[p])}</a></li>' for p in sorted(files) if p.startswith(s + "-")) + "</ul></div>"
            shelves[t["id"]] = shelves.get(t["id"], "") + (
                f'<div class="band sec shelf"><h2><a href="#{s}">{E(name)}</a></h2><div class="meter" data-meter="{s}"><i></i></div>'
                f'<p class="mtext" data-mtext="{s}"></p>{rows}</div>')
    sa_of = {c: s for s in course["milestone"] if s["kind"] == "assessment" for c in s["prereqs"]}
    for t in course["track"]:
        data = tracks[t["id"]]
        pages += track_page(t, data, mods, refs, [(f"#{p}", titles[p], "") for p in t.get("extras", [])], shelves.get(t["id"], ""))
        for info in data["module"]:
            c, pid = info["id"], mods[info["id"]]["id"]
            info |= {"track": t["id"], "track_name": t["name"]}
            practice = [(f"#{p}", titles[p], "แบบฝึกเพิ่ม") for p in EXTRA.get(pid, [])]
            practice += FLOW_IN_LESSON.get(pid, [])
            if c in sa_of:
                practice.append((f"#{sa_of[c]['page']}", titles[sa_of[c]["page"]], f"สอบปฏิบัติเมื่อจบ Level {mods[c]['level']}"))
            html_page, cards, index[pid] = lesson(c, info, mods, refs, ids, after, route, titles, practice, terms, names)
            pages += html_page
            deck += cards
            src = mods[c]["text"].splitlines()
            lost += [(pid, w) for w in lost_text("\n".join(src[:1] + src[next(i for i, l in enumerate(src) if "Prerequisite:" in l) + 1:]), html_page)]
    uses, keys = {}, {}
    for pid, path in files.items():
        if pid in index:
            continue
        series = next((s[0] for s in SERIES.values() if pid.startswith(s[0] + "-") or pid == s[0]), None)
        seq = sorted(p for p in files if p == series or p.startswith(series + "-")) if series else route
        html_page, index[pid] = doc_page(pid, path, ids, titles, seq)
        if pid == "workbook":
            html_page, uses = link_workbook(html_page)
        pages += html_page
        text = path.read_text(encoding="utf-8")
        lost += [(pid, w) for w in lost_text("\n".join(strip_footer(text.splitlines())), html_page)]
    exercises = {m.group(1): (h, x) for h, x in index["workbook"] if (m := re.match(r"(\d\.\d) ", x))}
    lesson_of = {p: m["id"] for data in tracks.values() for m in data["module"] for p in m.get("handbook", [])}
    for prefix in BOOKS:
        html_pages, idx, words, miss = handbook(prefix, names, titles, uses, exercises, lesson_of, mods)
        pages += html_pages
        index |= idx
        keys |= words
        lost += miss
    pages += exams_page(files, ids, mods, titles, overview) + contents_page(course, mods, titles, files, names)

    checked = [r for r in refs.values() if r["status"] in ("verified", "partially verified")]
    shown = [r for r in checked if r["opened"]]
    shown.sort(key=lambda r: (list(REF_KINDS.values()).index(r["kind"]), r["title"].lower()))
    rows = ""
    for r in shown:
        t = f'<a href="{E(r["url"])}" rel="noopener">{E(r["title"])}</a>' if r["url"] else E(r["title"])
        used = " ".join(r["used"])
        rows += (f'<li data-kind="{E(r["kind"])}" data-mods="{used}" data-text="{E((r["title"] + " " + used).lower())}"><div><b>{t}</b>'
                 f'<small>{E(r["kind"])} · เปิดอ่าน {r["date"]}{" (บางส่วน)" if r["status"] != "verified" else ""}</small></div>'
                 f'<span class="used">{E(used) or "ใช้ในภาคเสริม"}</span></li>')
    counts = {s: sum(1 for r in refs.values() if r["status"] == s) for s in ("verified", "partially verified", "candidate", "superseded")}
    per_mod = {c: sum(1 for r in shown if c in r["used"]) for c in mods}
    cover = "".join(f'<li data-n="{min(n, 2)}"><b>{c}</b><span><i style="width:{min(n, 11) / 11 * 100:.0f}%"></i></span><em>{n}</em></li>'
                    for c, n in per_mod.items())
    def listing(rs):
        return "".join(f'<li><b>{E(r["title"])}</b><small>{E(r["kind"])}</small></li>' for r in rs)

    unread = [r for r in checked if not r["opened"]]
    gaps = "".join(sorted(f"<li><b>{m['id']}</b><small>{E(g)}</small></li>" for data in tracks.values()
                          for m in data["module"] for g in m.get("gaps", [])))

    payload = {
        "tracks": [{"id": t["id"], "name": t["name"], "goal": t["goal"], "modules": t["modules"]}
                   for t in course["track"]],
        "modules": {c: {"id": m["id"], "name": m["name"], "level": m["level"], "hours": m["hours"], "pre": pre[c],
                        "labs": [l["id"] for l in m["labs"]], "why": why[c]} for c, m in mods.items()},
        "milestones": course["milestone"], "deck": deck, "titles": titles, "index": index, "keys": keys,
        "series": {s[0]: sorted(p for p in files if p.startswith(s[0] + "-")) for s in SERIES.values()}
                  | {b: [p for p in names if p.startswith(b + "-")] for b in BOOKS},
        "groups": [{"who": r[0], "start": r[1], "path": r[2], "mods": g[0]} for g, r in zip(GROUP_MODULES, parse_groups(overview))],
    }
    n_labs = sum(len(m["labs"]) for m in mods.values())
    page = TEMPLATE.read_text(encoding="utf-8")
    reps = {
        "{{PAGES}}": pages, "{{DATA}}": json.dumps(payload, ensure_ascii=False).replace("</", "<\\/"),
        "{{FLOWS}}": link_list(FLOWS),
        "{{NMOD}}": str(len(mods)), "{{NLAB}}": str(n_labs), "{{NREF}}": str(len(shown)), "{{HOURS}}": str(sum(mods[c]["hours"] for c in CORE)),
        "{{LIBRARY}}": rows, "{{KINDS}}": "".join(f'<button type="button" data-kind="{E(k)}" aria-pressed="false">{E(k)}</button>'
                                                   for k in REF_KINDS.values()),
        "{{MODOPTS}}": "".join(f'<option value="{c}">{c} {E(m["name"])}</option>' for c, m in mods.items()),
        "{{COVER}}": cover, "{{TODO}}": listing(r for r in refs.values() if r["status"] == "candidate"), "{{UNREAD}}": listing(unread),
        "{{NUNREAD}}": str(len(unread)), "{{GAPS}}": gaps,
        "{{NCAND}}": str(counts["candidate"]), "{{NZERO}}": str(sum(1 for n in per_mod.values() if not n)),
    }
    for k, v in reps.items():
        page = page.replace(k, v)
    left = re.findall(r"\{\{[A-Z]+\}\}", page)
    bad = [f"unfilled placeholder {x}" for x in left] + [f"text of the source is not on page #{p}: {w}" for p, w in lost[:20]]
    return page, bad, {"pages": len(index), "modules": len(mods), "labs": n_labs, "refs": len(shown), "deck": len(deck)}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--check", action="store_true", help="validate the curriculum data, write nothing")
    args = ap.parse_args()
    page, bad, stats = build()
    if page and not bad:
        bad = check_html(re.sub(r"<script>.*?</script>", "", page, flags=re.S))   # links built by the page script are not checked here
        if not args.check:
            out = pathlib.Path(args.out)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page, encoding="utf-8", newline="\n")
        print(f"{stats['pages']} pages ({stats['modules']} lessons) · {stats['labs']} labs · {stats['deck']} flashcards · "
              f"{stats['refs']} references · {len(page.encode('utf-8')) // 1024} KB")
    for b in bad:
        print("  PROBLEM", b)
    print(f"{len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

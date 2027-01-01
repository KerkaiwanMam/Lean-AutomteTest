"""Build the "knowledge map" course website (redesign, see docs/03-site-redesign-plan.md).

Usage (from the repo root):
    python "4. script folder/build_map_site.py"             # writes docs/site/prototype/index.html
    python "4. script folder/build_map_site.py" --check     # only validate the curriculum data

Data: docs/curriculum/course.toml (tracks, assessments) and docs/curriculum/<track>.toml (module
cards). Lessons stay in docs/modules/*.md; titles, hours, levels, labs and quizzes are read from
there, and references from "2. reference folder/references.md". Every track needs its own TOML file;
its lessons are put on the site when course.toml says `pages = true`. The fields are explained in
docs/curriculum/README.md. Python 3.11+ (tomllib), standard library only.
"""
import argparse
import html
import json
import pathlib
import re
import sys
import tomllib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_course_site import check as check_html  # noqa: E402
from build_course_site import collect, make_resolver  # noqa: E402
from mdsite import Renderer, split_row  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "docs" / "curriculum"
REFS = ROOT / "2. reference folder" / "references.md"
OUT = ROOT / "docs" / "site" / "prototype" / "index.html"
TEMPLATE = pathlib.Path(__file__).resolve().parent / "templates" / "map_site.html"
E = html.escape

KINDS = {"coding": "เขียนโค้ด", "design": "ออกแบบ", "analysis": "วิเคราะห์", "infra": "ระบบ"}
LEVELS = {"start": "อ่านก่อน", "core": "ใช้ทำ lab", "deep": "อ่านลึก"}
REF_KINDS = {"Standards & syllabi": "มาตรฐานและ syllabus", "Official tool documentation": "เอกสารทางการ",
             "Books": "หนังสือ", "Academic / industry research & expert articles": "งานวิจัยและบทความ"}
EMOJI = re.compile(r"^[^\w<&(\[]+")
NOT_OPENED = re.compile(r"search summary|not opened|secondary sources|via REF-|URL in course")   # checked, original not read
MODULE_KEYS = {"id", "prereqs", "why", "resources", "gaps", "lab"}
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
        name = re.search(r"^# \S+ [—-] (.+)$", text, re.M).group(1).replace("`", "")
        head = re.search(r"^> (.*Level.*)$", text, re.M).group(1)
        hours = re.search(r"⏱ (\d+)", head)
        labs = []
        for i, title in re.findall(r"^## 🧪 Lab (\S+) — (.+)$", text, re.M):
            m = re.search(r" \(([^()]*?)(\d+) นาที([^()]*)\)$", title)      # "(Exploratory tour, 45 นาที, กลุ่ม)"
            extra = " ".join(x.strip(" ,") for x in (m.group(1), m.group(3)) if x.strip(" ,")) if m else ""
            labs.append({"id": i, "title": title[:m.start()] if m else title, "min": int(m.group(2)) if m else 0,
                         "extra": extra.replace("optional", "ไม่บังคับ")})
        mods[code] = {"id": pid, "code": code, "name": name, "level": int(re.search(r"Level (\d)", head).group(1)),
                      "hours": int(hours.group(1)) if hours else 0, "labs": labs, "path": path, "text": text}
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


def chip(code, mods, live):
    m = mods[code]
    href = f"#{m['id']}" if code in live else "#home"
    pick = "" if code in live else f' data-pick="{code}"'
    return f'<a class="mchip" href="{href}"{pick} data-state="{code}"><b>{code}</b> {E(m["name"])}</a>'


def lesson(c, info, mods, refs, files, live, after, seq):
    m = mods[c]
    ids = {p.resolve(): pid for pid, p in files.items()}
    inner = make_resolver(m["path"], ids, m["id"])

    def resolve(target):                      # pages that are not built yet become plain text
        kind, value = inner(target)
        if kind == "page" and value.split("|")[0] not in {mods[x]["id"] for x in live}:
            return "file", target
        return (kind, value) if kind != "local" else ("file", target)

    rend = Renderer(resolve, page_id=m["id"])
    lines = m["text"].splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("> ") and "Level" in l) + 1
    body = rend.blocks(lines[start:])
    for lab in m["labs"]:
        card = lab_card(lab, next(l for l in info["lab"] if l["id"] == lab["id"]))
        body, n = re.subn(rf"(<h2 id=\"[^\"]*\">🧪 Lab {re.escape(lab['id'])} .*?</h2>)", lambda k: k.group(1) + card, body)
        if n != 1:
            raise SystemExit(f"Lab {lab['id']}: heading found {n} times in the lesson")
    body = re.sub(r"(<h[23] id=\"[^\"]*\">)[^\w<&(]+", r"\1", body)          # emoji stay in the source only
    body = body.replace("<hr>", "")
    toc = "".join(f'<a href="#{m["id"]}" data-sec="{E(h)}">{rend.inline(EMOJI.sub("", t))}</a>'
                  for lv, h, t in rend.headings if lv == 2)
    pre = "".join(chip(p, mods, live) for p in info["prereqs"]) or "<span>เริ่มได้เลย</span>"
    nxt = "".join(chip(p, mods, live) for p in after[c]) or "<span>จบสาย</span>"
    k = seq.index(c)
    pager = "".join(f'<a class="{cls}" href="#{mods[seq[j]]["id"]}"><small>{w}</small>{seq[j]} {E(mods[seq[j]]["name"])}</a>'
                    for cls, w, j in (("prev", "บทก่อนหน้า", k - 1), ("next", "บทถัดไป", k + 1)) if 0 <= j < len(seq))
    cards = quiz_cards(c, m["text"], rend)
    page = (
        f'<article id="{m["id"]}" class="page" hidden><header class="band lhead"><p class="crumb"><a href="#track-{info["track"]}">'
        f'สาย {E(info["track_name"])}</a> · Level {m["level"]} · {m["hours"]} ชั่วโมง · {len(m["labs"])} lab</p>'
        f'<h1><span class="code">{c}</span> {E(m["name"])}</h1><p class="why">{E(info["why"])}</p>'
        f'<div class="flowrow"><div><h2>ต้องผ่านก่อน</h2>{pre}</div><div><h2>เปิดทางไป</h2>{nxt}</div></div></header>'
        f'<div class="band read"><details class="toc" open><summary>ในบทนี้</summary><nav>{toc}'
        f'<a href="#{m["id"]}" data-sec="sources">แหล่งเรียนต่อ</a></nav></details>'
        f'<div class="body">{body}<h2 id="{m["id"]}__sources">แหล่งเรียนต่อ</h2>{resource_list(info, refs)}'
        f'<div class="finish"><label class="tickbox big"><input type="checkbox" id="done-{m["id"]}" data-done="{m["id"]}"> '
        f'เรียนบทนี้จบแล้ว</label><a class="btn ghost" href="#cards">ทบทวนด้วย flashcard {len(cards)} ใบ</a></div>'
        f'<nav class="pager">{pager}</nav></div></div></article>')
    return page, cards


def track_page(t, data, mods, refs, live):
    cards = ""
    for info in data["module"]:
        m = mods[info["id"]]
        labs = "".join(
            f'<li><label class="tickbox"><input type="checkbox" id="t-lab-{l["id"].replace(".", "-")}" data-lab="{l["id"]}"> '
            f'<span><b>Lab {l["id"]}</b> {E(l["title"])}</span></label><p>{E(i["deliverable"])}</p></li>'
            for l, i in zip(m["labs"], info.get("lab", [])))
        pre = "".join(chip(p, mods, live) for p in info["prereqs"])
        cards += (
            f'<details class="mcard" data-state="{m["code"]}" open><summary><span class="code">{m["code"]}</span>'
            f'<span class="t">{E(m["name"])}</span><span class="meta">{m["hours"]} ชั่วโมง · {len(m["labs"])} lab</span></summary>'
            f'<div class="mc"><p class="why">{E(info["why"])}</p><p class="prow"><b>ต้องผ่านก่อน</b> {pre}</p>'
            f'<div class="cols"><section><h3>แหล่งเรียน</h3>{resource_list(info, refs)}</section>'
            f'<section><h3>Lab และสิ่งที่ต้องส่ง</h3><ul class="labs">{labs}</ul></section></div>'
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
        f'<div class="graph" id="graph-{t["id"]}" data-track="{t["id"]}"></div><div class="inspect" id="inspect-{t["id"]}" aria-live="polite"></div></div></section>')


# ---------- page ----------
def build():
    files = collect()
    mods, refs = read_modules(files), read_refs()
    course, tracks = read_data()
    bad = validate(course, tracks, mods, refs, files)
    if bad:
        return None, bad, {}
    pre = reduce_edges({c: m["pre_all"] for c, m in mods.items()})
    after = {c: [d for d in pre if c in pre[d]] for c in mods}
    live = [c for t in course["track"] if t.get("pages") for c in t["modules"]]
    why = {m["id"]: m["why"] for data in tracks.values() for m in data["module"]}
    pages, deck = "", []
    for data in tracks.values():              # a source recommended in a card counts as used there
        for m in data["module"]:
            for r in m["resources"]:
                if m["id"] not in refs[r["ref"]]["used"]:
                    refs[r["ref"]]["used"] = sorted(refs[r["ref"]]["used"] + [m["id"]])
    for t in course["track"]:
        if not t.get("pages"):
            continue
        data = tracks[t["id"]]
        pages += track_page(t, data, mods, refs, live)
        for info in data["module"]:
            info |= {"track": t["id"], "track_name": t["name"]}
            html_page, cards = lesson(info["id"], info, mods, refs, files, live, after, t["modules"])
            pages += html_page
            deck += cards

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
        "tracks": [{"id": t["id"], "name": t["name"], "goal": t["goal"], "modules": t["modules"], "live": bool(t.get("pages"))}
                   for t in course["track"]],
        "modules": {c: {"id": m["id"], "name": m["name"], "level": m["level"], "hours": m["hours"], "pre": pre[c],
                        "labs": [l["id"] for l in m["labs"]], "why": why[c], "live": c in live} for c, m in mods.items()},
        "milestones": course["milestone"], "deck": deck,
    }
    n_labs = sum(len(m["labs"]) for m in mods.values())
    page = TEMPLATE.read_text(encoding="utf-8")
    reps = {
        "{{PAGES}}": pages, "{{DATA}}": json.dumps(payload, ensure_ascii=False).replace("</", "<\\/"),
        "{{NMOD}}": str(len(mods)), "{{NLAB}}": str(n_labs), "{{NREF}}": str(len(shown)), "{{NDECK}}": str(len(deck)),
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
    return page, [f"unfilled placeholder {x}" for x in left], {"modules": len(mods), "labs": n_labs, "refs": len(shown), "pages": len(live)}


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
        print(f"{stats['modules']} modules on the map · {stats['pages']} lessons built · {stats['labs']} labs · "
              f"{stats['refs']} references · {len(page.encode('utf-8')) // 1024} KB")
    for b in bad:
        print("  PROBLEM", b)
    print(f"{len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

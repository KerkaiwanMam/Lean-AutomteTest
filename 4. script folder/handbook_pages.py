"""Turn the two Robot Framework handbooks into pages of the course website.

Source: docs/site/handbook/*.html, the course copies made by sanitize_handbooks.py (identifiers removed).
Every chapter becomes one page ("hb-c4", "fm-s2") with the text unchanged; this module only changes the
wrapping: class names get a "k-" prefix so they cannot clash with the site, headings get ids for the page
menu and the search, links between chapters become links between pages, and Robot code is coloured at build
time (same rules as the script inside the handbooks). Used by build_course_site.py and site_pages.py.
Standard library only.
"""
import html
import pathlib
import re

HANDBOOK_DIR = pathlib.Path(__file__).resolve().parent.parent / "docs" / "site" / "handbook"
# prefix -> file, name, note, and the parts of the contents list (the same ones the handbook itself shows)
BOOKS = {
    "hb": {"file": "robot-framework-handbook.html", "name": "คู่มือช่าง Robot Framework",
           "note": "22 บท พร้อมแผนที่ User Guide และแผ่นโกง",
           "parts": [("ภาค 1 · พื้นฐาน", "c1 c2 c3 c4 c5 c6 c7"), ("ภาค 2 · โครงสร้าง", "c8 c9 c10"),
                     ("ภาค 3 · เทคนิค", "c11 c12 c13 c14 c15"), ("ภาค 4 · ตาม User Guide", "c16 c17 c18 c19 c20 ug2"),
                     ("ภาค 5 · ทีมและ production", "c21 c22"), ("อ้างอิง", "ug ap")]},
    "fm": {"file": "robot-framework-field-manual.html", "name": "คู่มือช่าง ภาค 2 · Field Manual",
           "note": "11 หัวข้อ: XPath, โครงไฟล์, กับดักหน้างาน",
           "parts": [("เริ่มต้นและพื้นฐาน", "s0 s1 s2 s3 s4"), ("ลงมือทำ", "s5 s6 s7"),
                     ("มองให้กว้างขึ้น", "s8 s9 s10")]},
}
FILES = {b["file"]: prefix for prefix, b in BOOKS.items()}

CTL = re.compile(r"IF|ELSE IF|ELSE|END|FOR|WHILE|TRY|EXCEPT|FINALLY|BREAK|CONTINUE|RETURN|IN|IN RANGE|IN ENUMERATE|AS|AND|VAR|GROUP")
SETTING = re.compile(r"\[(?:Documentation|Arguments|Tags|Setup|Teardown|Template|Timeout|Return)\]")


def plain(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def words(fragment):
    """All text without spaces, to compare a page with its source."""
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<!--.*?-->", "", fragment, flags=re.S))))


def _span(kind, text):
    return f'<span class="t-{kind}">{html.escape(text, quote=False)}</span>'


def _cell(cell):
    t = cell.strip()
    if re.fullmatch(r"\*\*\*.*\*\*\*", t):
        return _span("sec", cell)
    if SETTING.fullmatch(t):
        return _span("set", cell)
    if t == "..." or CTL.fullmatch(t):
        return _span("ctl", cell)
    return re.sub(r"((?:\$|@|%|&amp;)\{[^}]*\})", r'<span class="t-var">\1</span>', html.escape(cell, quote=False))


def highlight(code):
    """Colour Robot code. Takes and returns HTML text; the characters themselves do not change."""
    out = []
    for line in html.unescape(re.sub(r"<[^>]+>", "", code)).split("\n"):
        if line.lstrip().startswith("#"):
            out.append(_span("com", line))
            continue
        cut = line.find("  #", len(line) - len(line.lstrip()))
        body, comment = (line, "") if cut < 0 else (line[:cut], line[cut:])
        out.append("".join(p if not p.strip() else _cell(p) for p in re.split(r"( {2,}|\t+)", body))
                   + (_span("com", comment) if comment else ""))
    return "\n".join(out)


def _slug(text, taken):
    base = re.sub(r"[^\w\u0E00-\u0E7F]+", "-", text.lower()).strip("-") or "part"
    name, n = base, 2
    while name in taken:
        name, n = f"{base}-{n}", n + 1
    taken.add(name)
    return name


def convert(body, prefix, pid, home):
    """Handbook HTML -> page HTML. home: section id of the handbook -> chapter id that holds it."""
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r'<pre( class="plain")?>(.*?)</pre>',
                  lambda m: f"<pre>{m.group(2) if m.group(1) else highlight(m.group(2))}</pre>", body, flags=re.S)

    def prefixed(m):
        return 'class="' + " ".join(c if c.startswith("t-") else f"k-{c}" for c in m.group(1).split()) + '"'
    # only inside a tag: the same words can stand in a code sample
    body = re.sub(r"<[a-z][^>]*>", lambda t: re.sub(r'class="([^"]*)"', prefixed, t.group(0)), body)
    copy = '<button type="button" class="copy">คัดลอก</button>'
    body = body.replace('<div class="k-code">', f'<div class="code k-code">{copy}')
    body = re.sub(r'<table(?=[ >])', '<table class="k-table"', body)

    def link(target):
        chapter = home[target]          # KeyError = the handbook links to a section it does not have
        return f'href="#{prefix}-{chapter}"' + (f' data-sec="{target}"' if chapter != target else "")
    body = re.sub(r'(?<=<a )([^>]*?)href="#([^"]+)"', lambda m: m.group(1) + link(m.group(2)), body)
    body = re.sub(r'(?<=<a )([^>]*?)href="(https?://[^"]+)"', r'\1href="\2" rel="noopener"', body)

    taken, heads = set(re.findall(r'<h[34] id="([^"]+)"', body)), []

    def heading(m):
        level, attrs, inner = m.groups()
        text = plain(re.sub(r'<span class="k-upd".*?</span>|<a class="k-ext".*?</a>', "", inner))
        text = re.sub(r"^(\d+(?:\.\d+)+)(?=[^\s\d.])", r"\1 ", text)
        own = re.search(r'id="([^"]+)"', attrs)
        sid = own.group(1) if own else _slug(text, taken)
        up = int(level) - 1             # the chapter title is the h1 of its own page, so sections move up one level
        heads.append((up, sid, text))
        return f'<h{up} id="{pid}__{html.escape(sid)}"{re.sub(r" id=.[^ >]*", "", attrs)}>{inner}</h{up}>'
    body = re.sub(r"<h([34])([^>]*)>(.*?)</h\1>", heading, body, flags=re.S)
    body = re.sub(r"<(/?)h5(?=[ >])", r"<\1h4", body)
    return body, heads


def read_book(prefix):
    """-> {"front": page HTML, "front_heads": [...], "chapters": {id: {...}}} in reading order."""
    text = (HANDBOOK_DIR / BOOKS[prefix]["file"]).read_text(encoding="utf-8")
    main = re.sub(r"<(script|style)\b.*?</\1>", "", text[text.index('<header class="mast">'):], flags=re.S)
    raw = dict(re.findall(r'<section[^>]*\bid="([^"]+)"[^>]*>(.*?)</section>', main, re.S))
    keys = dict(re.findall(r'<section[^>]*\bid="([^"]+)" data-t="([^"]*)"', main))
    listed = " ".join(ids for _, ids in BOOKS[prefix]["parts"]).split()
    if listed != [i for i in raw if i in listed] or set(listed) != set(raw):
        raise SystemExit(f"{BOOKS[prefix]['file']}: chapters {list(raw)} differ from the parts list in handbook_pages.py")
    home = {i: i for i in raw}
    for chapter, body in raw.items():
        home |= {i: chapter for i in re.findall(r'<h[34] id="([^"]+)"', body)}
    chapters = {}
    for cid, body in raw.items():
        inner = re.fullmatch(r'\s*<div class="wrap">(.*)</div>\s*', body, re.S).group(1)
        m = re.match(r'\s*<div class="(?:chhead|shead)"><div class="(?:chnum|snum)">(.*?)</div><div>\s*<h2>(.*?)</h2>'
                     r'\s*<p class="sub">(.*?)</p>\s*</div></div>', inner, re.S)
        pid = f"{prefix}-{cid}"
        page, heads = convert(inner[m.end():], prefix, pid, home)
        num = m.group(1) if re.match(r"\w", m.group(1)) else ""
        chapters[cid] = {"num": num, "title": m.group(2), "name": plain(m.group(2)), "sub": m.group(3), "body": page,
                         "heads": heads, "keys": html.unescape(keys.get(cid, "")), "source": inner}
    mast = re.search(r'<header class="mast">\s*<div class="wrap">(.*?)</div>\s*</header>', main, re.S).group(1)
    about = dict(re.findall(r'<div class="parthead"><div class="wrap"><b>(.*?)</b><span>(.*?)</span>', main, re.S))
    lede = re.search(r'<p class="lede">(.*?)</p>', mast, re.S)
    motto = re.search(r"<h1>(.*?)</h1>", mast, re.S).group(1)
    front, heads = convert(mast[lede.end():], prefix, prefix, home)
    return {"motto": re.sub(r"<br\s*/?>", " ", motto), "lede": lede.group(1), "front": front, "front_heads": heads,
            "front_source": mast[lede.end():], "about": {k: plain(v) for k, v in about.items()}, "chapters": chapters}


def page_ids():
    """{page id: (code, name)} of both books, in reading order, index pages included."""
    out = {}
    for prefix, b in BOOKS.items():
        out[prefix] = ("", b["name"])
        for cid, c in read_book(prefix)["chapters"].items():
            out[f"{prefix}-{cid}"] = (c["num"], c["name"])
    return out


def link_workbook(page):
    """The workbook names chapters by number ("handbook บท 04 และ 16"): make the numbers links.
    -> (page, {chapter page id: [exercise numbers]}) read from its chapter table and its "อ่านก่อน" lines."""
    uses = {}

    def num(prefix, n, ex=()):
        pid = f"{prefix}-{'c' if prefix == 'hb' else 's'}{int(n)}"
        uses.setdefault(pid, []).extend(e for e in ex if e not in uses[pid])
        return f'<a href="#{pid}">{n}</a>'

    def before(m):
        ex = [m.group(1)]
        parts = m.group(3).split(" · ")
        for k, p in enumerate(parts):
            if p.lstrip().startswith("handbook บท"):
                parts[k] = re.sub(r"(?<![\w.-])(0[1-9]|1\d|2[0-2])(?![\w.])", lambda n: num("hb", n.group(1), ex), p)
            elif "คู่มือช่าง ภาค 2 หัวข้อ" in p:
                parts[k] = re.sub(r"(?<=หัวข้อ )(\d\d)", lambda n: num("fm", n.group(1), ex), p)
        return m.group(0)[:m.start(3) - m.start(0)] + " · ".join(parts)
    page = re.sub(r'<h3 id="[^"]*">(\d\.\d) ((?:(?!<h3).)*?<strong>อ่านก่อน:</strong>)((?:(?!</li>|<li>|</ul>).)*)', before, page, flags=re.S)

    def row(m):
        first, last, ex = m.group(1), m.group(3) or m.group(1), []
        for a, b, c in re.findall(r"(\d)\.(\d)(?:[–-]\d\.(\d))?", m.group(5)):
            ex += [f"{a}.{n}" for n in range(int(b), int(c or b) + 1)]
        for n in range(int(first), int(last) + 1):
            num("hb", n, ex)
        return ("<tr><td>" + num("hb", first) + (m.group(2) + num("hb", last) if m.group(3) else "")
                + "</td><td>" + m.group(4) + "</td><td>" + m.group(5))
    page, rows = re.subn(r"<tr><td>(\d\d)(?:([–-])(\d\d))?</td><td>(.*?)</td><td>(.*?)(?=</td>)", row, page)
    if rows < 20:
        raise SystemExit(f"workbook: only {rows} rows of the chapter table were read")
    return page, {k: sorted(v) for k, v in uses.items()}


def lost(source, page):
    """Text of a chapter that is not on its page, as the first differing piece ("" when complete)."""
    a, b = words(source), words(page.replace('<button type="button" class="copy">คัดลอก</button>', ""))
    if a in b:
        return ""
    k = next((i for i in range(0, len(a), 40) if a[i:i + 40] not in b), 0)
    return a[k:k + 60]

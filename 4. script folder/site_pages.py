"""Pages of the course website: which Markdown file is which page, how links between files
resolve, the tables read from docs/01-course-overview.md, and the checks on the finished page.
Used by build_course_site.py. Standard library only.

Instructor material (docs/instructor/: answer keys, final-exam banks, bug catalogue), audits and
drafts get no page on purpose: the site is for learners. Links to them, and to code in tests/ or
practice-app/, show the file path instead of a dead link.
"""
import html
import pathlib
import re

from handbook_pages import FILES as HANDBOOK_FILES
from mdsite import split_row

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
# The handbooks (made by sanitize_handbooks.py, identifiers removed) are pages of the site, see handbook_pages.py.
# A Markdown link to one of these files opens that page; each file also stays beside index.html as one long page.
HANDBOOK_DIR = (DOCS / "site" / "handbook").resolve()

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
    "m09": ["pw-ex"], "m10": ["pw-ex"], "m11": ["rsb", "workbook", "assignments", "robot-ex"],
    "m12": ["rsb", "workbook", "assignments", "robot-ex"], "m15": ["vhw"], "m17": ["pw-ex"],
}
# Lesson series in their own folder: docs/<folder>/README.md + NN-*.md -> "<prefix>", "<prefix>-NN"
SERIES = {
    "very-hard-way": ("vhw", "Test Automation the (Very) Hard Way"),
    "robot-step-by-step": ("rsb", "Robot Framework ทีละขั้น"),
}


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
    if parts[0] in SERIES and len(parts) == 2:
        prefix = SERIES[parts[0]][0]
        if stem == "README":
            return prefix
        m = re.match(r"(\d\d)-", p.name)
        return f"{prefix}-{m.group(1)}" if m else None
    return None


def collect():
    files = {}
    for path in sorted(DOCS.rglob("*.md"), key=lambda p: p.as_posix()):  # same order on Windows and Linux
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
            prefix = HANDBOOK_FILES[full.name]
            return "page", f"{prefix}-{anchor}" if anchor else prefix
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
    for target, anchor in sorted(set(re.findall(r'href="([\w-]+\.html)(?:#([^"]+))?"', page))):   # 3D pages
        flow = DOCS / "site" / "flows" / f"{target[:-5]}.toml"
        if not (flow.exists() and (DOCS / "site" / target).exists()):
            problems.append(f"link to a 3D page that is missing (run build_flow_pages.py): {target}")
        elif anchor and f'id = "{anchor}"' not in flow.read_text(encoding="utf-8").split("[[route]]", 1)[1]:
            problems.append(f"link to a route that does not exist: {target}#{anchor}")
    for target, anchor in sorted(set(re.findall(r'href="(handbook/[^"#]+)#([^"]+)"', page))):
        copy = DOCS / "site" / target
        if copy.exists() and f'id="{anchor}"' not in copy.read_text(encoding="utf-8"):
            problems.append(f"link to a handbook chapter that does not exist: {target}#{anchor}")
    for pid, sec in re.findall(r'href="#([^"]+)" data-sec="([^"]+)"', page):
        if f"{pid}__{html.unescape(sec)}" not in ids:
            problems.append(f"link to a missing section: #{pid} -> {html.unescape(sec)}")
    text = re.sub(r"<pre>.*?</pre>|<code>.*?</code>", "", page, flags=re.S)
    for name, pat in (("**", r"(?<!\*)\*\*(?!\*)"), ("](", r"\]\("), ("```", r"```")):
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


def lost_text(md, page_html):
    """Words of a Markdown file that are not on its page (a converter fault or a dropped paragraph)."""
    shown = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", page_html)))
    md = re.sub(r"<!--.*?-->|</?[a-z]+[^>]*>", " ", md, flags=re.S)
    md = re.sub(r"\]\((?:[^()\s]|\([^()]*\))*\)", " ", md)
    md = re.sub(r"[`*\\]", " ", html.unescape(md))
    return [w for w in re.findall(r"[\u0E00-\u0E7FA-Za-z0-9_.']{6,}", md) if w not in shown]

"""Make course copies of the two Robot Framework handbooks with bank/project identifiers removed.

The originals (INP-002 handbook, INP-003 field manual) live outside the repo and quote a real
project: names of its system, bank, screens, menus, fields, CSV columns, environments and Jenkins
nodes. CLAUDE.md requires those to be removed before anything enters the course, so this script:

1. reads each original,
2. replaces every identifier with a made-up one,
3. adds a short notice bar at the top (what was changed + a link back to the course site),
4. writes the copy to docs/site/handbook/<same file name>,
5. scans the copy and exits 1 if an identifier is left.

The real names are NOT in this file: a table of "real name -> made-up name" in a public repo would
undo the work. They are in `4. script folder/local/handbook-identifiers.json` (Git-ignored):
    sources            {file name: path of the original}
    replacements       [[old, new], ...]   plain text, applied in order: longest first
    word_replacements  [[regex, new], ...] applied after replacements
    menu_codes         {real code: made-up code}
    forbidden          [regex, ...]        extra patterns; every `old` above is forbidden as well
Never commit that file and never write a real name into the change log: describe it instead.

Usage (from the repo root):
    python "4. script folder/sanitize_handbooks.py"
    python "4. script folder/sanitize_handbooks.py" --handbook PATH --field-manual PATH
    python "4. script folder/sanitize_handbooks.py" --check-only     # scan the existing copies

Without the local file (another machine, CI) --check-only still runs the general rules in
GENERAL_FORBIDDEN and says that the project-specific names were not checked.

Re-run it whenever an original changes; then rebuild the site (build_course_site.py), which links
to the copies. Standard library only.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "docs" / "site" / "handbook"
LOCAL = pathlib.Path(__file__).resolve().parent / "local" / "handbook-identifiers.json"
NAMES = ("robot-framework-handbook.html", "robot-framework-field-manual.html")

# Rules that need no knowledge of the source project, so they can be public.
GENERAL_FORBIDDEN = [
    r"\[(?!9000\d\d\])\d{6}\]",                       # a menu code that is not one of the made-up 9000xx
    r"(?i)\b(?:scb|kbank|kasikorn|bbl|bualuang|ktb|krungthai|krungsri|ttb|gsb|baac|ghb|kkp|tisco|cimb|uob)(?![a-z0-9])",
    r"[A-Za-z]:\\Users\\",
    r"[\w.+-]+@[\w-]+\.(?:com|co\.th|net|org|th)\b",
    r"\b(?:10|172|192)\.\d{1,3}\.\d{1,3}\.\d{1,3}\b",
    r"https?://[\w.${}-]*(?:\.co\.th|\.local|\.internal|\.corp)\b",
]

# The bar scrolls away with the page: both handbooks pin their own contents button (phone) and sidebar
# (desktop) to the top of the window, and a pinned bar would cover them.
# The style lets long inline code wrap on a phone; code inside tables keeps its own scrolling.
NOTICE = (
    '<style>@media (max-width:920px){:not(pre):not(td):not(th)>code{'
    'white-space:pre-wrap;overflow-wrap:anywhere}}</style>'
    '<div style="background:#10223a;color:#fff;'
    'font:14px/1.45 system-ui,sans-serif;padding:8px 14px;display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center">'
    '<a href="../index.html#home" style="color:#fff;font-weight:700;text-decoration:underline">'
    '&larr; กลับ QA Automation Academy</a>'
    '<span style="opacity:.85">ฉบับในคอร์ส: ชื่อระบบ ธนาคาร หน้าจอ เมนู ฟิลด์ คอลัมน์ และรหัสของโปรเจกต์ต้นทาง '
    'ถูกแทนด้วยชื่อสมมติ (CoreApp, Payee, 9000xx) — โค้ดสำหรับฝึกจริงให้ใช้กับ ShopLab/LoanLab</span></div>'
)
MARK = "<!-- sanitized-by: sanitize_handbooks.py -->"


def load_local():
    """The Git-ignored table of real names, or None when this machine does not have it."""
    return json.loads(LOCAL.read_text(encoding="utf-8")) if LOCAL.exists() else None


def sanitize(text, table):
    total = 0
    for old, new in table["replacements"]:
        total += text.count(old)
        text = text.replace(old, new)
    for pat, new in table["word_replacements"]:
        text, n = re.subn(pat, new, text)
        total += n
    for old, new in table["menu_codes"].items():
        text, n = re.subn(rf"\b{old}\b", new, text)
        total += n
    if MARK not in text:
        text, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + MARK + NOTICE, text, count=1)
        if not n:
            raise SystemExit("no <body> tag: cannot add the notice bar")
    return text, total


def forbidden_patterns(table):
    """General rules plus, when the local table exists, every real name in any case, with the
    words joined by a space, hyphen, underscore or nothing (Foo Bar, foo_bar, FOO-BAR, fooBar)."""
    pats = list(GENERAL_FORBIDDEN)
    if table:
        pats += table["forbidden"] + [p for p, _ in table["word_replacements"]]
        pats += [rf"\b{code}\b" for code in table["menu_codes"]]
        for old, _ in table["replacements"]:
            if "<" in old:      # a tag is part of the match: only the exact text counts
                pats.append(re.escape(old))
                continue
            words = [re.escape(w) for w in re.split(r"[\s_'-]+", old) if w]
            pats.append(r"(?i)(?<![a-z0-9])" + r"[\s_-]*".join(words) + r"(?![a-z0-9])")
    return pats


def leftovers(text, patterns):
    found = []
    for pat in patterns:
        for m in re.finditer(pat, text):
            s = max(0, m.start() - 40)
            found.append(f"...{text[s:m.end() + 40]!r}...")
    return found


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--handbook", type=pathlib.Path, help="original handbook (default: path in the local file)")
    ap.add_argument("--field-manual", type=pathlib.Path, help="original field manual (default: path in the local file)")
    ap.add_argument("--check-only", action="store_true", help="only scan the copies in docs/site/handbook/")
    args = ap.parse_args()
    table = load_local()
    if table is None:
        print(f"note: {LOCAL.relative_to(ROOT).as_posix()} is not on this machine")
        if not args.check_only:
            print("cannot make the copies without the table of real names; only --check-only works here")
            return 1
        print("note: only the general rules are checked, not the names of the source project")
    sources = (table or {}).get("sources", {})
    given = dict(zip(NAMES, (args.handbook, args.field_manual)))
    src = {n: given[n] or pathlib.Path(sources.get(n, n)).expanduser() for n in NAMES}
    patterns = forbidden_patterns(table)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    problems = 0
    for name, path in src.items():
        out = OUT_DIR / name
        if args.check_only:
            if not out.exists():
                print(f"MISSING {out}")
                problems += 1
                continue
            text = out.read_text(encoding="utf-8")
        else:
            if not path.exists():
                print(f"MISSING source {path}")
                problems += 1
                continue
            text, total = sanitize(path.read_text(encoding="utf-8"), table)
            out.write_text(text, encoding="utf-8")
            print(f"{name}: {total} replacements -> {out.relative_to(ROOT).as_posix()}")
        left = leftovers(text, patterns)
        for line in left[:20]:
            print("  LEFT", line)
        problems += len(left)
        print(f"  {name}: {len(left)} identifier(s) left · {len(text.encode('utf-8')) // 1024} KB")
    print(f"{problems} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

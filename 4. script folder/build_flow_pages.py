"""Build the 3D file-route pages: docs/site/flows/<name>.toml + templates/flow3d.html -> docs/site/<name>.html.

Usage:  python "4. script folder/build_flow_pages.py"            # check the data, then write the pages
        python "4. script folder/build_flow_pages.py" --check    # also fail if a page on disk is out of date

The data describes real files, so this script proves it: every part that names a repository path must exist
(unless it says ``made = true``: the file appears after a run), and every code line of a step with
``source = "..."`` must still be in that file. A renamed file or changed keyword stops the build.

With ``imports = true`` the page also shows what each Robot file imports, who imports it, and the tests or
keywords inside. Both are read from the files at build time, never typed by hand.
"""
from __future__ import annotations

import html
import json
import re
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DATA_DIR = ROOT / "docs" / "site" / "flows"
TEMPLATE = HERE / "templates" / "flow3d.html"
SHAPES = {"file", "report", "gear", "window", "plug", "rack", "db", "folder", "cloud", "box"}
REPO_PATH = re.compile(r"^(\.github|tests|docs|practice-app|4\. script folder|2\. reference folder|requirements)[\w ./-]*$")


def squeeze(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def problems(data: dict) -> list[str]:
    out = []
    zones = {z["id"]: z for z in data["zone"]}
    parts = {p["id"]: p for p in data["part"]}
    if len(parts) != len(data["part"]):
        out.append("two parts share an id")
    for p in data["part"]:
        if p["zone"] not in zones:
            out.append(f"part {p['id']}: unknown zone {p['zone']}")
            continue
        x, z, w, d = zones[p["zone"]]["box"]
        if abs(p["at"][0] - x) > w / 2 or abs(p["at"][1] - z) > d / 2:
            out.append(f"part {p['id']}: stands outside its zone")
        if p["shape"] not in SHAPES:
            out.append(f"part {p['id']}: unknown shape {p['shape']}")
        if REPO_PATH.match(p["path"]) and not p.get("made") and not (ROOT / p["path"]).exists():
            out.append(f"part {p['id']}: no such path {p['path']}")
    for v in data["views"]:
        if not zones.get(v, {}).get("button"):
            out.append(f"view {v}: the zone needs a button label")
    for r in data["route"]:
        for n, s in enumerate(r["step"], 1):
            where = f"route {r['id']} step {n}"
            out += [f"{where}: unknown part {i}" for i in s["path"] if i not in parts]
            if not s.get("source"):
                continue
            src = ROOT / s["source"]
            if not src.exists():
                out.append(f"{where}: no such source {s['source']}")
                continue
            body = squeeze(src.read_text(encoding="utf-8-sig"))
            out += [f"{where}: not in {s['source']}: {line.strip()}" for line in s["code"].splitlines()
                    if line.strip() and squeeze(line) not in body]
    out += [f"edit '{e['want']}': unknown part {e['open']}" for e in data["edit"] if e["open"] not in parts]
    for q in data["quiz"]:
        if q["part"] not in parts or not 0 <= q["answer"] < len(q["options"]):
            out.append(f"quiz '{q['ask']}': bad part or answer")
    return out


def section(text: str, name: str) -> list[str]:
    """Lines of one ``*** name ***`` section."""
    m = re.search(rf"^\*\*\* {name}s? \*\*\*.*?$(.*?)(?=^\*\*\*|\Z)", text, re.M | re.S | re.I)
    return m.group(1).splitlines() if m else []


def add_robot_facts(data: dict) -> list[str]:
    """Fill ``uses`` (part ids) and ``inside`` (test or keyword names) from the real files."""
    by_path = {(ROOT / p["path"]).resolve(): p["id"] for p in data["part"]}
    by_name = {p["name"]: p["id"] for p in data["part"] if p["path"].startswith("pip: ")}
    out = []
    for p in data["part"]:
        src = (ROOT / p["path"])
        if p.get("made") or not src.is_file():
            continue
        text = src.read_text(encoding="utf-8-sig")
        if src.suffix in (".robot", ".resource"):
            uses = []
            for line in section(text, "Setting"):
                cells = re.split(r"\s{2,}|\t", line.strip())
                if cells[0] not in ("Resource", "Library", "Variables") or len(cells) < 2:
                    continue
                target = cells[1]
                found = by_name.get(target) or by_path.get((src.parent / target).resolve())
                if found:
                    uses.append(found)
                elif "/" in target or "." in target:
                    out.append(f"part {p['id']}: imports {target}, which is not on the page")
            p["uses"] = uses
            names = section(text, "Test Case" if src.suffix == ".robot" else "Keyword")
            p["inside"] = [re.split(r"\s{2,}|\t", n)[0] for n in names if n and not n[0].isspace() and n[0] != "#"]
        elif src.suffix == ".py":
            p["inside"] = re.findall(r'@keyword\("([^"]+)"', text)
    return out


def build(data: dict) -> str:
    page = TEMPLATE.read_text(encoding="utf-8")
    for key in ("title", "search", "heading"):
        page = page.replace("{{" + key.upper() + "}}", html.escape(data[key]))
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"), indent=1).replace("</", "<\\/")
    return page.replace("{{DATA}}", payload)


def main(argv: list[str]) -> int:
    bad = 0
    for path in sorted(DATA_DIR.glob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        found = problems(data)
        if data.get("imports") and not found:
            found = add_robot_facts(data)
        target = ROOT / "docs" / "site" / f"{path.stem}.html"
        if not found:
            page = build(data)
            if "--check" in argv and (not target.exists() or target.read_text(encoding="utf-8") != page):
                found = [f"{target.relative_to(ROOT)} is out of date: run build_flow_pages.py"]
            elif "--check" not in argv:
                target.write_text(page, encoding="utf-8")
        steps = sum(len(r["step"]) for r in data["route"])
        proven = sum(bool(s.get("source")) for r in data["route"] for s in r["step"])
        print(f"{path.stem}: {len(data['part'])} parts, {len(data['route'])} routes, {steps} steps "
              f"({proven} with code proven against the source), {len(found)} problem(s)")
        for f in found:
            print("  -", f)
        bad += len(found)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

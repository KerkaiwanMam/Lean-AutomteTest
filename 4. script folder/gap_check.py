"""Check the evidence behind the content-gap report, and print its totals.

Usage:  python "4. script folder/gap_check.py" [--list]
        --list   also print every item that is not "taught"

Reads docs/audit/gap-topics.toml.  A person decides each status by reading the lessons; this script
only proves that the evidence still holds:
  taught / thin  -> the quoted words are in the named lesson
  draft          -> the quoted words are in docs/02-master-curriculum.md
  absent         -> the regex matches nothing in docs/modules (so a later lesson that fills the gap makes it fail)
It also counts the learning objectives per syllabus against [expect].  Exit code 1 if anything is off.
"""
from __future__ import annotations

import re
import sys
import tomllib
from collections import Counter

from _common import ROOT

STATUSES = ("taught", "thin", "draft", "missing")


def check(name, item, lessons, draft):
    """Problems of one item, in plain words."""
    status, problems = item.get("s"), []
    if status not in STATUSES:
        return [f"{name}: unknown status {status!r}"]
    if status in ("taught", "thin"):
        prefix, _, words = item.get("at", "").partition("|")
        files = [f for f in lessons if words and f.startswith(prefix)]
        if len(files) != 1:
            problems.append(f"{name}: 'at' must be LESSON|WORDS and name one lesson, found {files}")
        elif words not in lessons[files[0]]:
            problems.append(f"{name}: {files[0]} no longer contains: {words}")
    if status == "draft" and (not item.get("at") or item["at"] not in draft):
        problems.append(f"{name}: the draft curriculum does not contain: {item.get('at')}")
    if status in ("draft", "missing") and not item.get("absent"):
        problems.append(f"{name}: needs 'absent'")
    if item.get("absent"):
        for file, text in lessons.items():
            if m := re.search(item["absent"], text, re.I):
                problems.append(f"{name}: {file} now mentions {m.group(0)!r}, read it and update the status")
    return problems


def main(argv):
    data = tomllib.loads((ROOT / "docs/audit/gap-topics.toml").read_text(encoding="utf-8"))
    lessons = {p.name: p.read_text(encoding="utf-8") for p in sorted((ROOT / "docs/modules").glob("M*.md"))}
    draft = (ROOT / "docs/02-master-curriculum.md").read_text(encoding="utf-8")
    problems = []
    for name, item in data["lo"].items():
        problems += check(name, item, lessons, draft)
    for item in data["topic"]:
        problems += check(item["id"], item, lessons, draft)

    print(f"{'':<10}{'total':>6}" + "".join(f"{s:>9}" for s in STATUSES))
    for syllabus, expected in data["expect"].items():
        rows = [v["s"] for k, v in data["lo"].items() if k.startswith(syllabus + "-")]
        count = Counter(rows)
        print(f"{syllabus:<10}{len(rows):>6}" + "".join(f"{count[s]:>9}" for s in STATUSES))
        if len(rows) != expected:
            problems.append(f"{syllabus}: {len(rows)} objectives listed, the syllabus has {expected}")
    count = Counter(t["s"] for t in data["topic"])
    print(f"{'topics':<10}{len(data['topic']):>6}" + "".join(f"{count[s]:>9}" for s in STATUSES)
          + f"   without a lab: {sum(not t['lab'] for t in data['topic'])}")
    if "--list" in argv:
        for name, item in [*data["lo"].items(), *((t["id"], t) for t in data["topic"])]:
            if item["s"] != "taught":
                print(f"[{item['s']:<7}] {name:<14} {item.get('n') or item.get('name')}")
    for p in problems:
        print("PROBLEM", p)
    print(f"\n{len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

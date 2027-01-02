"""Run every content check in one go (use before and after each edit).

Usage:  python "4. script folder/run_all.py" [paths...]
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = [
    ("Structure audit (modules)", ["audit_structure.py"], False),
    ("Structure audit (master curriculum)", ["audit_structure.py", "--curriculum"], False),
    ("Structure audit (Very Hard Way lessons vs checker)", ["audit_structure.py", "--vhw"], False),
    ("Structure audit (Robot step-by-step lessons vs snapshots)", ["audit_structure.py", "--rsb"], False),
    ("Weekly plan vs module hours (overview section 7 vs 3)", ["audit_structure.py", "--plan"], False),
    ("TOC (master curriculum)", ["md_toc.py", "docs/02-master-curriculum.md", "--check"], False),
    ("Links", ["check_links.py"], True),
    ("Handbook copies (no source identifiers left)", ["sanitize_handbooks.py", "--check-only"], False),
    ("Course website (curriculum data, build, links, no lost text)", ["build_course_site.py"], False),
    ("3D file pages (paths, code excerpts, pages up to date)", ["build_flow_pages.py", "--check"], False),
    ("Text lint", ["text_lint.py"], True),
    ("Fact-check queue", ["extract_claims.py"], True),
    ("Content gap report (evidence still holds)", ["gap_check.py"], False),
    ("Final exam bank", ["exam_bank.py", "check"], False),
]


def main(argv):
    results = []
    for title, cmd, takes_paths in STEPS:
        print(f"\n===== {title} =====", flush=True)
        args = [sys.executable, str(HERE / cmd[0]), *cmd[1:], *(argv if takes_paths else [])]
        code = subprocess.call(args, cwd=HERE.parent)
        results.append((title, code))
    print("\n===== Summary =====")
    for title, code in results:
        print(f"{'PASS' if code == 0 else 'FINDINGS'}  {title}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Workbook 6.6 — solution: are the unit tests and the parity test strong enough to trust?

Puts ONE bug at a time into a COPY of order_cases.py (the real file is never touched), then runs
both checks on the copy. A bug that neither check catches ("survived") means a rule nobody tests:
add a test before trusting the migration.

Run from tests/robot (needs robot on PATH, i.e. the venv active):
    python solutions/workbook/L6_csv_logic/run_mutations.py
Exit code: 0 = every bug caught, 1 = at least one survived, 2 = a bug could not be inserted.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGACY = HERE.parents[2] / "exercises" / "L6_csv_logic" / "order_cases_keywords.resource"
DATA = HERE.parents[2] / "exercises" / "L6_csv_logic" / "data"

# (name, exact text in order_cases.py, text with the bug)
MUTATIONS = [
    ("line number off by one", "line = index + 2", "line = index + 1"),
    ("forgot * in forbidden characters", "FORBIDDEN_ID_CHARS = '<>:\"/\\\\|?*'", "FORBIDDEN_ID_CHARS = '<>:\"/\\\\|?'"),
    ("BOM not removed", 'encoding="utf-8-sig"', 'encoding="utf-8"'),
    ("missing columns not checked", "    if missing:\n", "    if False:\n"),
    ("quantity 100 accepted", "MIN_QUANTITY, MAX_QUANTITY = 1, 99", "MIN_QUANTITY, MAX_QUANTITY = 1, 100"),
    ("class name shown in Robot errors", "    ROBOT_SUPPRESS_NAME = True\n", "    ROBOT_SUPPRESS_NAME = False\n"),
    ("IDs not trimmed before matching", "[i.strip() for i in (ids or \"\").split(\";\") if i.strip()]",
     "[i for i in (ids or \"\").split(\";\") if i.strip()]"),
    ("selection order instead of file order", 'return [c for c in cases if c["Test Case ID"] in wanted]',
     'return [c for w in wanted for c in cases if c["Test Case ID"] == w]'),
]


def run(cmd, cwd):
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", env=env)


def main() -> int:
    source = (HERE / "order_cases.py").read_text(encoding="utf-8")
    robot = shutil.which("robot")
    if not robot:
        print("robot not found on PATH — activate the venv first")
        return 2
    survived = 0
    print(f"{'bug':<40} {'unit':<8} {'parity':<8}")
    for name, old, new in MUTATIONS:
        if source.count(old) != 1:
            print(f"cannot insert '{name}': the text was found {source.count(old)} times (expected 1)")
            return 2
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "copy"
            shutil.copytree(HERE, work, ignore=shutil.ignore_patterns("__pycache__", "run_mutations.py"))
            (work / "order_cases.py").write_text(source.replace(old, new), encoding="utf-8")
            unit = run([sys.executable, "-m", "unittest", "discover", "-s", str(work)], work)
            parity = run([robot, "--outputdir", str(Path(tmp) / "out"), "--console", "none",
                          "--variable", f"LEGACY:{LEGACY}", "--variable", f"DATA:{DATA}",
                          str(work / "parity.robot")], work)
        by_unit, by_parity = unit.returncode != 0, parity.returncode != 0
        survived += not (by_unit or by_parity)
        mark = lambda caught: "caught" if caught else "-"
        print(f"{name:<40} {mark(by_unit):<8} {mark(by_parity):<8}{'' if by_unit or by_parity else '  <-- SURVIVED'}")
    print(f"{len(MUTATIONS)} bugs, {len(MUTATIONS) - survived} caught, {survived} survived")
    return 1 if survived else 0


if __name__ == "__main__":
    sys.exit(main())

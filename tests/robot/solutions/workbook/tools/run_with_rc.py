"""Workbook 6.5 — tell "tests failed" apart from "the run itself broke" (handbook chapters 17 and 22).

Robot Framework return codes (User Guide 7.5.1, section 3.1.3 "Return codes"):
    0          all tests passed
    1-249      that many tests failed
    250        250 or more failures
    251        help or version information printed
    252        invalid data or command line option
    253        execution stopped by user
    255        unexpected internal error

A CI job that only checks "rc != 0" treats a typo in the command line exactly like a failed test.
This wrapper maps them to three outcomes a pipeline can act on:
    exit 0  PASSED    — every test passed
    exit 1  FAILED    — the suite ran and some tests failed  (a product or test problem: read the report)
    exit 2  BROKEN    — the suite could not run as intended  (fix the pipeline/data before reading any report)

Usage (from tests/robot):
    python solutions/workbook/tools/run_with_rc.py --outputdir results/ci solutions/workbook/L2_04_tags_skip.robot
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROBOT = Path(sys.executable).with_name("robot.exe" if sys.platform == "win32" else "robot")
MEANING = {251: "help or version printed", 252: "invalid data or command line option",
           253: "execution stopped by user", 255: "unexpected internal error"}


def classify(rc: int) -> tuple[int, str]:
    if rc == 0:
        return 0, "PASSED — all tests passed"
    if 1 <= rc <= 249:
        return 1, f"FAILED — {rc} test(s) failed"
    if rc == 250:
        return 1, "FAILED — 250 or more tests failed"
    return 2, f"BROKEN — rc {rc}: {MEANING.get(rc, 'unknown return code')}"


def main(argv: list[str]) -> int:
    rc = subprocess.call([str(ROBOT), *argv])
    code, text = classify(rc)
    print(f"\nrobot rc={rc} -> {text}")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

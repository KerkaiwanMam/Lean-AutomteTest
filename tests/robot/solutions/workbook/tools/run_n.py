"""Workbook 8.5 — run the same suite N times and keep every output.xml (run_01.xml, run_02.xml ...).

    python solutions/workbook/tools/run_n.py 20 results/runs/l5-starter exercises/L5_flaky.robot -- --randomize tests

Everything after "--" goes to robot unchanged. Running N times means sending N times the requests, so the
script refuses a BASE_URL whose host is not on the practice list (same rule as exercise 8.6).
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

ALLOWED_HOSTS = {"localhost", "127.0.0.1"}


def main(argv):
    if "--" in argv:
        cut = argv.index("--")
        argv, robot_args = argv[:cut], argv[cut + 1:]
    else:
        robot_args = []
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", type=int)
    ap.add_argument("outdir")
    ap.add_argument("suite")
    a = ap.parse_args(argv)
    if a.runs < 1:
        ap.error("runs must be 1 or more")
    host = urlsplit(os.environ.get("BASE_URL", "http://localhost:3000")).hostname
    if host not in ALLOWED_HOSTS:
        sys.exit(f"Refused: BASE_URL host {host!r} is not a practice host {sorted(ALLOWED_HOSTS)}. "
                 "Repeating a suite N times against a shared or real system is load, not testing.")
    robot = shutil.which("robot")
    if not robot:
        sys.exit("robot not found on PATH — activate the course venv first")
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    for i in range(1, a.runs + 1):
        xml = out / f"run_{i:02d}.xml"
        rc = subprocess.run([robot, "--output", str(xml), "--log", "NONE", "--report", "NONE",
                             "--console", "none", *robot_args, a.suite]).returncode
        print(f"run {i:02d}: rc={rc} -> {xml}")
        if rc >= 250:  # 250+ = the run itself broke (bad option, stopped, internal error): stop, do not count it
            sys.exit(f"run {i} could not execute (rc {rc}) — fix the command before measuring")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

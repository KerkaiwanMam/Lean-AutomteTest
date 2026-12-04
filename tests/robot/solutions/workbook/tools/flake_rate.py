"""Workbook 8.5 — read many output.xml files of the same suite and classify every test.

    python solutions/workbook/tools/flake_rate.py results/runs/l5-starter/run_*.xml

For each test: runs, fails, fail rate with a 95% Wilson score interval, a class (stable-pass, stable-fail,
FLAKY, skip) and its two most common first lines of failure. "Fails 30% (95% CI 15-52%)" is something a
developer can act on; "it fails sometimes" is not.

Wilson interval: NIST/SEMATECH e-Handbook of Statistical Methods, section 7.2.4.1. Unlike the plain
p +/- z*sqrt(p(1-p)/n) interval it never goes below 0 or above 1, which matters for 0/20 or 20/20.
Results are read with robot.api.ExecutionResult, so the files can also be output.json (RF 7).
"""
import glob
import math
import sys
from collections import Counter, defaultdict

from robot.api import ExecutionResult, ResultVisitor


def wilson(fails, n, z=1.96):
    """95% Wilson score interval for fails/n, as (low, high) between 0 and 1."""
    if n == 0:
        return 0.0, 0.0
    p = fails / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


def classify(statuses):
    ran = [s for s in statuses if s != "SKIP"]
    if not ran:
        return "skip"
    if all(s == "PASS" for s in ran):
        return "stable-pass"
    if all(s == "FAIL" for s in ran):
        return "stable-fail"
    return "FLAKY"


class Collect(ResultVisitor):
    def __init__(self):
        self.status = defaultdict(list)
        self.names = {}
        self.messages = defaultdict(Counter)

    def visit_test(self, test):
        self.names[test.full_name] = test.name
        self.status[test.full_name].append(test.status)
        if test.status == "FAIL":
            first = (test.message.splitlines() or ["(no message)"])[0]
            self.messages[test.full_name][first[:90]] += 1


def main(patterns):
    paths = sorted({p for pattern in patterns for p in glob.glob(pattern)})  # PowerShell does not expand *
    if not paths:
        sys.exit("no output files matched: " + " ".join(patterns))
    c = Collect()
    for path in paths:
        ExecutionResult(path).visit(c)
    print(f"{len(paths)} runs")
    print(f'{"test":40} {"runs":>4} {"fail":>4} {"fail%":>6}  {"95% CI":>9}  class')
    for name, statuses in c.status.items():
        n = sum(1 for s in statuses if s != "SKIP")
        f = statuses.count("FAIL")
        lo, hi = wilson(f, n)
        rate = f / n * 100 if n else 0
        print(f"{c.names[name][:40]:40} {n:>4} {f:>4} {rate:>5.0f}%  {lo * 100:>3.0f}-{hi * 100:<3.0f}%  "
              f"{classify(statuses)}")
        for msg, k in c.messages[name].most_common(2):
            print(f"      {k}x {msg}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: python flake_rate.py <output files or glob ...>")
    sys.exit(main(sys.argv[1:]))

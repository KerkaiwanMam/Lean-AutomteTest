"""Workbook 8.3 — prove (or disprove) that two tests used the same resource at the same time.

Reads lines "resource,start,end" (epoch seconds) written by Simulate Order With Account and reports every
pair of uses of one resource whose time ranges overlap. Exit code 1 when an overlap is found.

    python solutions/workbook/tools/check_overlap.py results/l8-state/accounts_log.csv
"""
import csv
import sys
from collections import defaultdict


def overlaps(rows):
    by_resource = defaultdict(list)
    for name, start, end in rows:
        by_resource[name].append((float(start), float(end)))
    found = []
    for name, uses in sorted(by_resource.items()):
        uses.sort()
        for (s1, e1), (s2, e2) in zip(uses, uses[1:]):
            if s2 < e1:  # the next use started before the previous one ended
                found.append((name, s1, e1, s2, e2))
    return by_resource, found


def main(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = [r for r in csv.reader(f) if r]
    by_resource, found = overlaps(rows)
    for name, uses in sorted(by_resource.items()):
        print(f"{name}: used {len(uses)} times")
    for name, s1, e1, s2, e2 in found:
        print(f"OVERLAP {name}: {s1:.3f}-{e1:.3f} and {s2:.3f}-{e2:.3f} ({e1 - s2:.2f} s at the same time)")
    print(f"{len(found)} overlap(s) in {len(rows)} uses")
    return 1 if found else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python check_overlap.py <usage_log.csv>")
    sys.exit(main(sys.argv[1]))

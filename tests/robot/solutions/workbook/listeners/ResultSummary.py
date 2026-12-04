"""Workbook 6.2 — a listener (API version 3) that writes one CSV row per test (handbook chapter 19).

Usage (from tests/robot):
    robot --listener solutions/workbook/listeners/ResultSummary.py --outputdir results/wb6 solutions/workbook/L2_04_tags_skip.robot
    robot --listener "solutions/workbook/listeners/ResultSummary.py:my-summary.csv" ...      (custom file name)

Output: <outputdir>/summary.csv with suite, test, status, elapsed seconds, tags, requirement tags, message.
Why: a CSV is what a test manager, a spreadsheet or a dashboard can read without opening log.html.
Failures are also printed on the console as soon as they happen, so a long run shows problems early.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

from robot.libraries.BuiltIn import BuiltIn


class ResultSummary:
    ROBOT_LISTENER_API_VERSION = 3

    def __init__(self, filename: str = "summary.csv"):
        self.filename = filename
        self.rows: list[list[str]] = []
        self.out_dir = Path(".")

    def start_suite(self, data, result):
        # ${OUTPUT DIR} can be read only while tests run — at close() the execution context is gone
        # (RF 7.5.1: "RobotNotRunningError: Cannot access execution context"). Read it at the start.
        if result.parent is None:
            self.out_dir = Path(BuiltIn().get_variable_value("${OUTPUT DIR}", "."))

    def end_test(self, data, result):
        tags = [str(t) for t in result.tags]
        self.rows.append([
            result.parent.longname, result.name, result.status,
            f"{result.elapsed_time.total_seconds():.2f}",
            " ".join(tags),
            " ".join(t for t in tags if t.upper().startswith(("REQ-", "LL-"))),
            result.message.replace("\n", " ")[:300],
        ])
        if result.status == "FAIL":
            # ASCII only: a Windows console using cp1252 cannot print symbols such as a check mark,
            # and a listener that raises here would lose this line on exactly the machines that need it.
            first_line = result.message.splitlines()[0][:160] if result.message else ""
            sys.__stdout__.write(f"\n  FAIL {result.name}: {first_line}\n")

    def close(self):
        path = self.out_dir / self.filename
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["suite", "test", "status", "elapsed_s", "tags", "requirements", "message"])
            writer.writerows(self.rows)
        sys.__stdout__.write(f"Summary:  {path}\n")

"""Workbook 6.3 — a pre-run modifier: run only the tests that cover the requirements under change
(handbook chapter 18).

Usage (from tests/robot):
    robot --prerunmodifier "solutions/workbook/modifiers/SelectRequirements.py:REQ-PRC-03:REQ-AUTH-03" solutions/workbook

Why not just --include? The list of requirements usually comes from a ticket or an impact analysis.
The modifier also FAILS LOUDLY when a requirement has no test at all — --include would only say that
nothing matched, and a CI job that runs zero tests can look green.
"""
from __future__ import annotations

from robot.api import SuiteVisitor


class SelectRequirements(SuiteVisitor):

    def __init__(self, *requirements: str):
        self.wanted = {r.upper() for r in requirements}
        self.found: set[str] = set()

    def start_suite(self, suite):
        kept = []
        for test in suite.tests:
            tags = {str(t).upper() for t in test.tags}
            hit = tags & self.wanted
            if hit:
                self.found |= hit
                kept.append(test)
        suite.tests = kept

    def end_suite(self, suite):
        suite.suites = [s for s in suite.suites if s.test_count > 0]
        if suite.parent is None:
            missing = sorted(self.wanted - self.found)
            if missing:
                raise ValueError(f"No test covers requirement(s): {', '.join(missing)}. "
                                 "Add tests, or fix the tag spelling in the test files.")

    def visit_test(self, test):
        pass  # nothing to do per test; start_suite already filtered

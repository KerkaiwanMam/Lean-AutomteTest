"""Pre-Rebot modifier: marks slow tests in the log and report without changing any result (Module 12 §10).

    robot --prerebotmodifier reporting/FlagSlowTests.py:2 tests                    # limit: 2 seconds
    rebot --prerebotmodifier reporting/FlagSlowTests.py:2 --tagstatinclude slow --outputdir results/slow results/output.xml

A modifier runs when log/report/xunit files are generated. ``output.xml`` of the run itself stays untouched,
so the raw evidence is never rewritten. PASS stays PASS: a slow test is information, not a product defect.
"""
from robot.api import SuiteVisitor


class FlagSlowTests(SuiteVisitor):
    def __init__(self, limit_seconds: float = 5.0):
        self.limit = float(limit_seconds)

    def visit_test(self, test):
        seconds = test.elapsed_time.total_seconds()
        if seconds > self.limit:
            test.tags.add("slow")
            note = f"Slow: {seconds:.1f} s (limit {self.limit:g} s)"
            test.message = f"{test.message}\n\n{note}" if test.message else note

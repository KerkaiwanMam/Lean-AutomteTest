"""Turns output.xml into one JSON record per requirement, ready for a test management tool (Module 12 §10).

    python reporting/export_results.py results/output.xml results/requirements.json

Runs AFTER the tests, so it also works on combined or merged results and can be repeated without running them again.
Rules (a team decision, kept in one place): a requirement is FAIL if any of its tests failed, NOT RUN if every
test was skipped, else PASS. Tests without a requirement tag are listed, so that they are not lost silently.
"""
import json
import re
import sys
from pathlib import Path

from robot.api import ExecutionResult, ResultVisitor

REQUIREMENT = re.compile(r"^(REQ|LL)-[A-Z]+-\d+", re.IGNORECASE)


class RequirementResults(ResultVisitor):
    def __init__(self):
        self.requirements: dict[str, list[dict]] = {}
        self.untraced: list[str] = []

    def visit_test(self, test):
        ids = [str(tag).upper() for tag in test.tags if REQUIREMENT.match(str(tag))]
        record = {"test": test.full_name, "status": test.status,
                  "seconds": round(test.elapsed_time.total_seconds(), 2), "message": test.message}
        for req in ids:
            self.requirements.setdefault(req, []).append(record)
        if not ids:
            self.untraced.append(test.full_name)


def verdict(tests: list[dict]) -> str:
    statuses = {t["status"] for t in tests}
    return "FAIL" if "FAIL" in statuses else "PASS" if "PASS" in statuses else "NOT RUN"


def export(output_xml: str) -> dict:
    visitor = RequirementResults()
    ExecutionResult(output_xml).visit(visitor)
    return {
        "requirements": [{"id": req, "status": verdict(tests), "tests": tests}
                         for req, tests in sorted(visitor.requirements.items())],
        "testsWithoutRequirement": visitor.untraced,
    }


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python reporting/export_results.py OUTPUT_XML RESULT_JSON")
    data = export(sys.argv[1])
    Path(sys.argv[2]).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    for r in data["requirements"]:
        print(f"{r['id']:<12} {r['status']:<8} {len(r['tests'])} test(s)")
    print(f"{len(data['testsWithoutRequirement'])} test(s) without a requirement tag")

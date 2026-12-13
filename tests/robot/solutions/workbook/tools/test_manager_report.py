"""Unit tests for manager_report.py (standard library + Robot Framework, which the project already needs).

    python -m unittest discover -s solutions/workbook/tools -p "test_*.py"
"""
import datetime
import io
import os
import tempfile
import textwrap
import unittest

from robot import run

from manager_report import (coverage, main, pass_rate, quarantine, read_result, release_status, trend)

TODAY = datetime.date(2026, 12, 13)


def t(name, status, *tags, message=""):
    return {"name": name, "full_name": "S." + name, "status": status, "tags": list(tags), "message": message}


SCOPE = [{"id": "LL-A-01", "title": "a", "priority": "High"},
         {"id": "LL-B-01", "title": "b", "priority": "Medium"}]


class PassRate(unittest.TestCase):
    def test_skip_is_not_in_the_denominator(self):
        self.assertEqual(pass_rate([t("1", "PASS"), t("2", "FAIL"), t("3", "SKIP")]), 50.0)

    def test_nothing_ran_is_no_data_not_zero(self):
        self.assertIsNone(pass_rate([t("1", "SKIP")]))
        self.assertIsNone(pass_rate([]))


class Coverage(unittest.TestCase):
    def test_states(self):
        items, percent = coverage(SCOPE + [{"id": "LL-C-01", "title": "c", "priority": "Low"},
                                           {"id": "LL-D-01", "title": "d", "priority": "Low"}],
                                  [t("1", "PASS", "LL-A-01"), t("2", "FAIL", "LL-A-01"),
                                   t("3", "PASS", "ll-b-01"), t("4", "SKIP", "LL-C-01")])
        self.assertEqual([i["state"] for i in items], ["failing", "passing", "only skipped", "not covered"])
        self.assertEqual(percent, 50.0)   # failing still counts as covered: a test ran for it

    def test_tag_match_is_case_insensitive_like_robot(self):
        items, _ = coverage(SCOPE[:1], [t("1", "PASS", "ll-a-01")])
        self.assertEqual(items[0]["state"], "passing")


class Quarantine(unittest.TestCase):
    def test_age_and_missing_date(self):
        rows = quarantine([t("old", "SKIP", "quarantine", "since:2026-11-01"),
                           t("nodate", "SKIP", "Quarantine"), t("normal", "PASS")], TODAY)
        self.assertEqual([(r["name"], r["age"]) for r in rows], [("old", 42), ("nodate", None)])

    def test_bad_date_is_treated_as_missing(self):
        self.assertIsNone(quarantine([t("x", "SKIP", "quarantine", "since:13/12/2026")], TODAY)[0]["age"])


class ReleaseStatus(unittest.TestCase):
    def test_untested_high_item_blocks(self):
        items, _ = coverage(SCOPE, [t("1", "PASS", "LL-B-01")])
        status, reasons = release_status(items, [], [])
        self.assertEqual(status, "NOT READY")
        self.assertIn("LL-A-01", reasons[0])

    def test_failure_outside_high_scope_is_a_risk_not_a_block(self):
        items, _ = coverage(SCOPE, [t("1", "PASS", "LL-A-01"), t("2", "FAIL", "LL-B-01")])
        self.assertEqual(release_status(items, [t("2", "FAIL")], [])[0], "READY WITH RISKS")

    def test_quarantine_on_the_limit_is_still_fine(self):
        items, _ = coverage(SCOPE, [t("1", "PASS", "LL-A-01"), t("2", "PASS", "LL-B-01")])
        self.assertEqual(release_status(items, [], [{"name": "q", "status": "SKIP", "age": 14}])[0], "READY")
        self.assertEqual(release_status(items, [], [{"name": "q", "status": "SKIP", "age": 15}])[0],
                         "READY WITH RISKS")


class Trend(unittest.TestCase):
    def test_needs_two_runs_of_the_same_stage(self):
        rows = [{"stage": "nightly", "pass_rate": "90.0"}, {"stage": "smoke", "pass_rate": "100.0"}]
        self.assertIsNone(trend(rows, "nightly"))
        rows.append({"stage": "nightly", "pass_rate": "80.0"})
        self.assertEqual(trend(rows, "nightly"), {"runs": 2, "low": 80.0, "high": 90.0, "first": 90.0, "last": 80.0})


class EndToEnd(unittest.TestCase):
    """Runs a tiny real suite so the reader is tested on files Robot wrote, in XML and in JSON."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        suite = os.path.join(cls.tmp.name, "demo.robot")
        with open(suite, "w", encoding="utf-8") as f:
            f.write(textwrap.dedent("""\
                *** Test Cases ***
                Paid
                    [Tags]    LL-A-01
                    No Operation
                Broken
                    [Tags]    LL-B-01
                    Fail    balance 9000 != 9400
                Parked
                    [Tags]    quarantine    since:2026-11-01
                    No Operation
                """))
        for name in ("output.xml", "output.json"):
            outdir = os.path.join(cls.tmp.name, "nightly-" + name.split(".")[1])
            run(suite, outputdir=outdir, output=name, log="NONE", report="NONE", skip="quarantine",
                stdout=io.StringIO(), stderr=io.StringIO())

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_xml_and_json_give_the_same_numbers(self):
        xml = read_result(os.path.join(self.tmp.name, "nightly-xml", "output.xml"))
        js = read_result(os.path.join(self.tmp.name, "nightly-json", "output.json"))
        self.assertEqual([(x["name"], x["status"]) for x in xml["tests"]],
                         [("Paid", "PASS"), ("Broken", "FAIL"), ("Parked", "SKIP")])
        self.assertEqual([(x["name"], x["status"]) for x in js["tests"]],
                         [(x["name"], x["status"]) for x in xml["tests"]])

    def test_report_file(self):
        scope = os.path.join(self.tmp.name, "scope.csv")
        with open(scope, "w", encoding="utf-8") as f:
            f.write("id,title,priority\nLL-A-01,a,High\nLL-B-01,b,Medium\nLL-C-01,c,High\n")
        out = os.path.join(self.tmp.name, "report.md")
        history = os.path.join(self.tmp.name, "history.csv")
        import contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            main([os.path.join(self.tmp.name, "nightly-json", "output.json"), "--scope", scope,
                  "--history", history, "--out", out, "--today", "2026-12-13"])
        with open(out, encoding="utf-8") as f:
            report = f.read()
        self.assertIn("**1. Status: NOT READY** — LL-C-01 (c) is not covered.", report)
        self.assertIn("| Pass rate of tests that ran | 50.0% (1 of 2) · skipped 1 |", report)
        self.assertIn("Quarantined: Parked — 42 days", report)
        self.assertIn("not measured", report)
        with open(history, encoding="utf-8") as f:
            self.assertEqual(len(f.read().splitlines()), 2)   # header + one line for this run


if __name__ == "__main__":
    unittest.main()

"""Unit tests for automate_score.py (standard library only).

    python -m unittest discover -s solutions/workbook/tools -p "test_*.py"
"""
import unittest

from automate_score import evaluate

BASE = dict(name="x", runs_per_month="4", manual_min_per_run="120", build_hours="16",
            maint_min_per_run="15", risk="4", stability="4", oracle="5", feasibility="4")


def row(**changes):
    return {**BASE, **{k: str(v) for k, v in changes.items()}}


class Gates(unittest.TestCase):
    def test_no_oracle_stays_manual_even_if_cheap(self):
        self.assertEqual(evaluate(row(oracle=2))[0], "manual")

    def test_gates_are_checked_before_money(self):
        self.assertEqual(evaluate(row(feasibility=1))[0], "blocked")
        self.assertEqual(evaluate(row(stability=2))[0], "wait-until-stable")

    def test_oracle_gate_wins_over_the_other_gates(self):
        self.assertEqual(evaluate(row(oracle=1, feasibility=1, stability=1))[0], "manual")

    def test_score_out_of_range_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(row(risk=7))


class BreakEven(unittest.TestCase):
    def test_repetitive_high_risk_case_is_automated(self):
        verdict, _, runs, months = evaluate(row())
        self.assertEqual(verdict, "automate")
        self.assertEqual(runs, 10)  # 16*60 / (120-15) = 9.14 -> 10 runs
        self.assertAlmostEqual(months, 2.5)

    def test_upkeep_eating_all_savings_never_pays_back(self):
        verdict, _, runs, _ = evaluate(row(maint_min_per_run=120))
        self.assertEqual((verdict, runs), ("manual", None))

    def test_high_risk_allows_a_longer_payback(self):
        slow = row(runs_per_month=1)  # 10 months
        self.assertEqual(evaluate({**slow, "risk": "4"})[0], "automate")
        self.assertEqual(evaluate({**slow, "risk": "3"})[0], "manual-review-later")

    def test_limit_is_inclusive(self):
        self.assertEqual(evaluate(row(runs_per_month=10 / 6, risk=3))[0], "automate")  # exactly 6.0 months

    def test_cases_that_never_run_never_pay_back(self):
        self.assertEqual(evaluate(row(runs_per_month=0))[0], "manual-review-later")


if __name__ == "__main__":
    unittest.main()

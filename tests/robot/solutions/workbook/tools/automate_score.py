"""Workbook 8.7 — decide which candidate cases to automate: hard gates first, then the break-even point.

    python solutions/workbook/tools/automate_score.py exercises/L8_automate/candidates.csv

Columns: runs_per_month, manual_min_per_run, build_hours, maint_min_per_run, and four 1-5 scores:
risk (cost of a miss), stability (how often the screen/requirement changes; 5 = stable),
oracle (can a machine decide pass/fail; 5 = fully), feasibility (access, environment, test data; 5 = ready).

Break-even (runs) = build time / (manual time per run - maintenance time per run)   — same formula as M05.
The 6- and 12-month limits are this team's example policy, not a standard: change them for your team and
say so in the report.
"""
import csv
import math
import sys

SCALES = ("risk", "stability", "oracle", "feasibility")
PAYBACK_LIMIT_MONTHS = {"high_risk": 12, "normal": 6}  # example policy, see module docstring


def evaluate(row):
    """Return (verdict, reason, break_even_runs or None, break_even_months or None)."""
    score = {k: int(row[k]) for k in SCALES}
    for k, v in score.items():
        if not 1 <= v <= 5:
            raise ValueError(f'{row["name"]}: {k}={v} must be between 1 and 5')
    # 1) gates: fail any one and the money does not matter
    if score["oracle"] <= 2:
        return "manual", "no pass/fail rule a machine can apply (needs human judgement)", None, None
    if score["feasibility"] <= 2:
        return "blocked", "missing access, environment or test data - fix that first", None, None
    if score["stability"] <= 2:
        return "wait-until-stable", "screen or requirement still changes often; upkeep would eat the gain", None, None
    # 2) break-even
    saved = float(row["manual_min_per_run"]) - float(row["maint_min_per_run"])
    if saved <= 0:
        return "manual", "upkeep per run is not less than doing it by hand - never pays back", None, None
    runs = math.ceil(float(row["build_hours"]) * 60 / saved)
    per_month = float(row["runs_per_month"])
    months = runs / per_month if per_month > 0 else math.inf
    # 3) a costly miss justifies waiting longer for the payback
    limit = PAYBACK_LIMIT_MONTHS["high_risk" if score["risk"] >= 4 else "normal"]
    if months <= limit:
        return "automate", f"pays back in {months:.1f} months (limit {limit} at risk={score['risk']})", runs, months
    return "manual-review-later", f"pays back in {months:.1f} months, over the {limit}-month limit", runs, months


def main(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        verdict, why, runs, _ = evaluate(row)
        be = "-" if runs is None else f"{runs} runs"
        print(f'{row["name"][:48]:48} {verdict:20} break-even {be:>9}  {why}')
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python automate_score.py <candidates.csv>")
    sys.stdout.reconfigure(encoding="utf-8")  # names are Thai; a cp1252 console would raise UnicodeEncodeError
    sys.exit(main(sys.argv[1]))

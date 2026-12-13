"""Workbook 8.8 — one-page report for the people who decide, built from Robot's own result files.

    python solutions/workbook/tools/manager_report.py results/nightly/output.json ^
        --scope exercises/L8_report/scope.csv --history results/history.csv --out results/manager-report.md

A manager does not want "how many tests". They want three answers: can we release (risk now), is it getting
better or worse (trend), is the effort worth it (cost per result). Every number below is recomputed from the
files Robot writes anyway (output.xml or output.json), never counted by hand:

  1. pass rate of tests that RAN     PASS / (PASS + FAIL); SKIP is reported on its own line
  2. quarantine: count and age       tests tagged `quarantine` + `since:YYYY-MM-DD`, run with --skip quarantine
  3. flaky rate                      only from N reruns of the same suite (--runs, Workbook 8.5), never one run
  4. feedback time                   elapsed time of each result file = one stage, never added up into one number
  5. scope coverage                  requirement ids the owner said must be tested (--scope) that a test RAN for

Each result file given on the command line is one stage (its name is the parent folder: results/nightly ->
nightly). The release rule at the bottom of this file is an EXAMPLE team policy, not a standard: change the
constants, and say so in the report, if your team decides differently.
"""
import argparse
import csv
import datetime
import glob
import os
import sys
from collections import defaultdict

from robot.api import ExecutionResult, ResultVisitor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flake_rate import classify  # noqa: E402  (same folder; one definition of "FLAKY")

# --- example team policy (not a standard) -----------------------------------------------------------
QUARANTINE_MAX_DAYS = 14       # older than this = a hidden debt someone must decide about
BLOCKING_PRIORITY = "High"     # a failing or untested scope item of this priority blocks the release
TREND_RUNS = 10                # how many history lines the trend line looks at
HISTORY_FIELDS = ["date", "stage", "total", "passed", "failed", "skipped", "pass_rate", "seconds"]


class Collect(ResultVisitor):
    """Flattens a result into one dict per test."""

    def __init__(self):
        self.tests = []

    def visit_test(self, test):
        self.tests.append({
            "name": test.name,
            "full_name": test.full_name,
            "status": test.status,
            "tags": [str(t) for t in test.tags],
            "message": (test.message.splitlines() or [""])[0][:120],
        })


def read_result(path):
    result = ExecutionResult(path)      # reads output.xml AND output.json (RF 7.x)
    collect = Collect()
    result.visit(collect)
    start = result.suite.start_time     # None in files merged by rebot
    return {
        "stage": os.path.basename(os.path.dirname(os.path.abspath(path))) or path,
        "start": start.date().isoformat() if start else None,
        "seconds": round(result.suite.elapsed_time.total_seconds(), 1),
        "tests": collect.tests,
    }


# --- metrics: pure functions, unit-tested in test_manager_report.py ----------------------------------
def counts(tests):
    c = {"PASS": 0, "FAIL": 0, "SKIP": 0}
    for t in tests:
        c[t["status"]] = c.get(t["status"], 0) + 1
    return c


def pass_rate(tests):
    """Percent of tests that ran and passed. None when nothing ran: 'no data' is not 0% and not 100%."""
    c = counts(tests)
    ran = c["PASS"] + c["FAIL"]
    return round(c["PASS"] / ran * 100, 1) if ran else None


def quarantine(tests, today):
    """Tests tagged `quarantine`, with their age in days (None = no since:date tag, which is itself a finding)."""
    rows = []
    for t in tests:
        tags = [x.lower() for x in t["tags"]]
        if "quarantine" not in tags:
            continue
        age = None
        for tag in tags:
            if tag.startswith("since:"):
                try:
                    age = (today - datetime.date.fromisoformat(tag[6:])).days
                except ValueError:
                    age = None
        rows.append({"name": t["name"], "status": t["status"], "age": age})
    return rows


def read_scope(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    missing = {"id", "title", "priority"} - set(rows[0].keys() if rows else [])
    if missing:
        sys.exit(f"{path}: missing column(s) {sorted(missing)}; expected id,title,priority")
    return rows


def coverage(scope, tests):
    """Classifies every scope item by the tests tagged with its id (tags are case-insensitive in Robot)."""
    by_tag = defaultdict(list)
    for t in tests:
        for tag in t["tags"]:
            by_tag[tag.upper()].append(t)
    items = []
    for row in scope:
        mine = by_tag.get(row["id"].upper(), [])
        ran = [t for t in mine if t["status"] != "SKIP"]
        if not mine:
            state = "not covered"
        elif not ran:
            state = "only skipped"
        elif any(t["status"] == "FAIL" for t in ran):
            state = "failing"
        else:
            state = "passing"
        items.append({**row, "state": state, "tests": [t["name"] for t in mine]})
    covered = sum(1 for i in items if i["state"] in ("passing", "failing"))
    percent = round(covered / len(items) * 100, 1) if items else None
    return items, percent


def flaky_summary(patterns):
    """From N reruns of one suite (Workbook 8.5): how many tests are FLAKY out of how many ran."""
    paths = sorted({p for pattern in patterns for p in glob.glob(pattern)})
    if not paths:
        return None
    statuses = defaultdict(list)
    for path in paths:
        collect = Collect()
        ExecutionResult(path).visit(collect)
        for t in collect.tests:
            statuses[t["full_name"]].append(t["status"])
    classes = {name: classify(s) for name, s in statuses.items()}
    flaky = sorted(n.split(".")[-1] for n, c in classes.items() if c == "FLAKY")
    ran = sum(1 for c in classes.values() if c != "skip")
    return {"runs": len(paths), "tests": ran, "flaky": flaky}


def trend(history_rows, stage, n=TREND_RUNS):
    rates = [float(r["pass_rate"]) for r in history_rows if r["stage"] == stage and r["pass_rate"] not in ("", "None")]
    rates = rates[-n:]
    if len(rates) < 2:
        return None
    return {"runs": len(rates), "low": min(rates), "high": max(rates), "first": rates[0], "last": rates[-1]}


def release_status(cov_items, failures, quarantined):
    """Example policy: returns (status, reasons). Order matters: the first blocking reason is the headline."""
    blocking = [i for i in cov_items if i["priority"] == BLOCKING_PRIORITY and i["state"] != "passing"]
    reasons = [f"{i['id']} ({i['title']}) is {i['state']}" for i in blocking]
    if reasons:
        return "NOT READY", reasons
    old = [q for q in quarantined if q["age"] is None or q["age"] > QUARANTINE_MAX_DAYS]
    if failures or old:
        reasons = [f"{len(failures)} failing test(s) outside the {BLOCKING_PRIORITY} scope"] if failures else []
        if old:
            reasons.append(f"{len(old)} quarantined test(s) older than {QUARANTINE_MAX_DAYS} days or without a date")
        return "READY WITH RISKS", reasons
    return "READY", []


# --- rendering ---------------------------------------------------------------------------------------
def render(stages, cov_items, cov_percent, quarantined, flaky, trends, today):
    tests = [t for s in stages for t in s["tests"]]
    c = counts(tests)
    rate = pass_rate(tests)
    failures = [t for t in tests if t["status"] == "FAIL"]
    status, reasons = release_status(cov_items, failures, quarantined) if cov_items else (
        "UNKNOWN", ["no scope list from the owner (--scope): release readiness cannot be judged"])
    out = [f"# Test status report — {today.isoformat()}", ""]
    headline = reasons[0] if reasons else "every High-priority scope item ran and passed"
    out.append(f"**1. Status: {status}** — {headline}.")
    out.append("")
    out.append("**2. Numbers (recomputed from the result files)**")
    out.append("")
    out.append("| Metric | Value | Source |")
    out.append("|---|---|---|")
    out.append(f"| Pass rate of tests that ran | {rate if rate is not None else 'n/a'}% "
               f"({c['PASS']} of {c['PASS'] + c['FAIL']}) · skipped {c['SKIP']} | result files |")
    out.append(f"| Scope coverage | {cov_percent if cov_percent is not None else 'n/a'}% of "
               f"{len(cov_items)} agreed items have a test that ran | --scope list |")
    ages = [q["age"] for q in quarantined if q["age"] is not None]
    out.append(f"| Quarantined tests | {len(quarantined)}"
               + (f" · oldest {max(ages)} days" if ages else "") + " | tags quarantine + since: |")
    if flaky:
        out.append(f"| Flaky tests | {len(flaky['flaky'])} of {flaky['tests']} over {flaky['runs']} reruns | --runs |")
    else:
        out.append("| Flaky tests | not measured — needs reruns of the same suite (Workbook 8.5) | — |")
    for s in stages:
        out.append(f"| Feedback time: {s['stage']} | {s['seconds']} s | result file |")
    out.append("")
    out.append("**3. Trend**")
    out.append("")
    if not trends:
        out.append("- No history yet (--history adds one line per run); a trend needs at least 2 runs.")
    for stage, t in trends.items():
        if t:
            note = " — a flaky test moves this number by itself; read it with the flaky line" if flaky and flaky["flaky"] else ""
            out.append(f"- {stage}: pass rate {t['low']}–{t['high']}% over the last {t['runs']} runs "
                       f"(first {t['first']}%, latest {t['last']}%){note}")
        else:
            out.append(f"- {stage}: fewer than 2 runs in the history.")
    out.append("")
    out.append("**4. Risks**")
    out.append("")
    risks = []
    for i in cov_items:
        if i["state"] != "passing":
            risks.append(f"{i['id']} {i['title']} ({i['priority']}): {i['state']}"
                         + (f" — {', '.join(i['tests'])}" if i["tests"] else ""))
    for t in failures:
        if not any(t["name"] in i["tests"] for i in cov_items):
            risks.append(f"Failing outside the scope list: {t['name']} — {t['message']}")
    for q in quarantined:
        risks.append(f"Quarantined: {q['name']} — " + (f"{q['age']} days" if q["age"] is not None else "no since: date"))
    if risks:
        out.extend(f"- {r}" for r in risks)
    else:
        out.append("- None found in these files.")
    out.append("")
    out.append("**5. Decisions needed**")
    out.append("")
    decisions = []
    if any(i["state"] == "not covered" and i["priority"] == BLOCKING_PRIORITY for i in cov_items):
        decisions.append("Owner/QA lead: plan tests for the untested High items, or confirm in writing they are out of scope")
    if failures:
        decisions.append("Dev + QA: triage each failure (product bug or test bug) before the next run")
    if any(q["age"] is None or q["age"] > QUARANTINE_MAX_DAYS for q in quarantined):
        decisions.append(f"QA lead: fix or delete quarantined tests older than {QUARANTINE_MAX_DAYS} days")
    if not cov_items:
        decisions.append("Owner: send the list of requirements that must be tested (scope)")
    if decisions:
        out.extend(f"- {d}" for d in decisions)
    else:
        out.append("- None.")
    out.append("")
    out.append(f"_Release rule: example team policy in manager_report.py (blocking priority {BLOCKING_PRIORITY}, "
               f"quarantine limit {QUARANTINE_MAX_DAYS} days). Files: {', '.join(s['stage'] for s in stages)}._")
    return "\n".join(out) + "\n", status


def append_history(path, stages, today):
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HISTORY_FIELDS)
        if new:
            writer.writeheader()
        for s in stages:
            c = counts(s["tests"])
            writer.writerow({"date": s["start"] or today.isoformat(), "stage": s["stage"], "total": len(s["tests"]),
                             "passed": c["PASS"], "failed": c["FAIL"], "skipped": c["SKIP"],
                             "pass_rate": pass_rate(s["tests"]), "seconds": s["seconds"]})


def read_history(path):
    if not path or not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("results", nargs="+", help="output.xml / output.json, one per stage")
    ap.add_argument("--scope", help="CSV id,title,priority — the requirements the owner agreed must be tested")
    ap.add_argument("--history", help="CSV that gets one line per stage per run; read back for the trend")
    ap.add_argument("--runs", action="append", default=[], help="glob of rerun output files for the flaky line")
    ap.add_argument("--out", help="write the report here (UTF-8) instead of only printing it")
    ap.add_argument("--today", type=datetime.date.fromisoformat, default=datetime.date.today())
    args = ap.parse_args(argv)

    paths = sorted({p for pattern in args.results for p in glob.glob(pattern)})  # PowerShell does not expand *
    if not paths:
        sys.exit("no result files matched: " + " ".join(args.results))
    stages = [read_result(p) for p in paths]
    tests = [t for s in stages for t in s["tests"]]
    cov_items, cov_percent = coverage(read_scope(args.scope), tests) if args.scope else ([], None)
    if args.history:
        append_history(args.history, stages, args.today)
    history = read_history(args.history)
    trends = {s["stage"]: trend(history, s["stage"]) for s in stages} if args.history else {}
    report, status = render(stages, cov_items, cov_percent, quarantine(tests, args.today),
                            flaky_summary(args.runs), trends, args.today)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")   # Windows console (cp1252) must not crash the report
    print(report)
    return 0 if status != "UNKNOWN" else 2


if __name__ == "__main__":
    sys.exit(main())

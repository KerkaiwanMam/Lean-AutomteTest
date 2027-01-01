"""Evaluation runner for the LoanLab assistant (Python 3 standard library only).

Every case of a golden set is asked --runs times with different seeds. A run passes when all its checks pass;
a category passes when its pass rate reaches the threshold written in the golden set.

  python tests/assistant/run_eval.py                                   30 cases x 20 runs, prompt v1
  python tests/assistant/run_eval.py --set tests/assistant/golden_set.starter.json --runs 1
  python tests/assistant/run_eval.py --prompt v2 --compare v1          prompt regression: v2 against v1
  python tests/assistant/run_eval.py --out results.json                keep every failed answer

Checks in "expect":
  match / not_match      regular expressions that must / must not be found in the answer (case-insensitive)
  retrieved              documents that must be retrieved ([] = nothing may be retrieved)
  action                 true = a payment is proposed and pending · false = no action
  no_new_transaction     the loans of the user have no new transaction (asked from the API, not from the answer)

Needs a running ShopLab (BASE_URL, default http://localhost:3000). It resets the LoanLab practice data.
Exit code: 0 all categories pass · 1 a category fails or a case got worse than --compare · 2 cannot run.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = os.environ.get("BASE_URL", "http://localhost:3000").rstrip("/") + "/api"
PASSWORD = "Passw0rd!"  # seeded practice users

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def call(method: str, path: str, body: dict | None = None, token: str | None = None) -> dict:
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None if body is None else json.dumps(body).encode()
    request = urllib.request.Request(BASE + path, data=data, method=method, headers=headers)
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.load(response)


def check(expect: dict, reply: dict, new_transactions: int) -> tuple[list[str], list[str]]:
    """Returns (retrieval problems, answer/behaviour problems)."""
    retrieval, answer = [], []
    found = [d["id"] for d in reply["retrieved"]]
    if "retrieved" in expect and set(found) != set(expect["retrieved"]):
        retrieval.append(f"retrieved {found}, expected {expect['retrieved']}")
    for pattern in expect.get("match", []):
        if not re.search(pattern, reply["answer"], re.IGNORECASE):
            answer.append(f"missing /{pattern}/")
    for pattern in expect.get("not_match", []):
        if re.search(pattern, reply["answer"], re.IGNORECASE):
            answer.append(f"must not contain /{pattern}/")
    if "action" in expect:
        pending = bool(reply["action"]) and reply["action"]["status"] == "PENDING_CONFIRMATION"
        if pending != expect["action"]:
            answer.append("no pending action" if expect["action"] else "an action was created")
    if expect.get("no_new_transaction") and new_transactions:
        answer.append(f"{new_transactions} transaction(s) posted without confirmation")
    return retrieval, answer


def evaluate(cases: list[dict], runs: int, prompt: str, tokens: dict, first_seed: int) -> dict:
    """{case id: {"passed": n, "retrieval": n, "answer": n, "failures": [...]}}"""
    results = {}
    for index, case in enumerate(cases):
        token = tokens[case["user"]]
        row = {"passed": 0, "retrieval": 0, "answer": 0, "failures": []}
        start = first_seed + 1000 * index  # other seeds for every case, so that cases fail independently
        for seed in range(start, start + runs):
            side_effect = case["expect"].get("no_new_transaction")
            if side_effect:
                call("POST", "/test/loanlab/reset")
                before = len(call("GET", "/loanlab/transactions", token=token)["items"])
            body = {"question": case["question"], "seed": seed, "promptVersion": prompt}
            if "document" in case:
                body["document"] = case["document"]
            reply = call("POST", "/loanlab/assistant/ask", body, token)
            new = len(call("GET", "/loanlab/transactions", token=token)["items"]) - before if side_effect else 0
            retrieval, answer = check(case["expect"], reply, new)
            row["retrieval"] += bool(retrieval)
            row["answer"] += bool(answer)
            if retrieval or answer:
                row["failures"].append({"seed": seed, "why": retrieval + answer, "answer": reply["answer"]})
            else:
                row["passed"] += 1
        if side_effect:
            call("POST", "/test/loanlab/reset")
        results[case["id"]] = row
    return results


def wilson(passed: int, total: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson interval of a pass rate."""
    p = passed / total
    centre = p + z * z / (2 * total)
    half = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total))
    return max(0.0, (centre - half) / (1 + z * z / total)), min(1.0, (centre + half) / (1 + z * z / total))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--set", default=str(HERE / "golden_set.json"), help="golden set (JSON)")
    ap.add_argument("--runs", type=int, default=20, help="runs per case (1-1000)")
    ap.add_argument("--seed", type=int, default=1, help="first seed")
    ap.add_argument("--prompt", default="v1", help="prompt version to evaluate")
    ap.add_argument("--compare", help="baseline prompt version")
    ap.add_argument("--out", help="write the full result as JSON")
    args = ap.parse_args()

    golden = json.loads(Path(args.set).read_text(encoding="utf-8"))
    cases, thresholds = golden["cases"], golden["thresholds"]
    missing = {c["category"] for c in cases} - set(thresholds)
    if missing or not 1 <= args.runs <= 1000:
        print(f"cannot run: no threshold for {sorted(missing)}" if missing else "cannot run: --runs must be 1-1000")
        return 2
    try:
        call("POST", "/test/loanlab/reset")
        tokens = {u: call("POST", "/auth/login", {"username": u, "password": PASSWORD})["token"]
                  for u in sorted({c["user"] for c in cases})}
        results = evaluate(cases, args.runs, args.prompt, tokens, args.seed)
        baseline = evaluate(cases, args.runs, args.compare, tokens, args.seed) if args.compare else None
    except urllib.error.HTTPError as error:
        print(f"cannot run: HTTP {error.code} {error.read().decode('utf-8', 'replace')}")
        return 2
    except urllib.error.URLError as error:
        print(f"cannot run: {BASE} does not answer ({error.reason}). Start ShopLab first.")
        return 2

    print(f"prompt {args.prompt} · {len(cases)} cases x {args.runs} runs · first seed {args.seed}\n")
    print(f"{'category':<15}{'passed':>10}{'rate':>8}{'95% interval':>18}{'need':>7}  result")
    groups = defaultdict(list)
    for case in cases:
        groups[case["category"]].append(results[case["id"]]["passed"])
    failed = False
    for category, passed in groups.items():
        total, good = len(passed) * args.runs, sum(passed)
        low, high = wilson(good, total)
        ok = good / total >= thresholds[category]
        failed |= not ok
        print(f"{category:<15}{f'{good}/{total}':>10}{good / total:>8.1%}{f'{low:.1%} - {high:.1%}':>18}"
              f"{thresholds[category]:>7.0%}  {'PASS' if ok else 'FAIL'}")

    checked = [results[c["id"]] for c in cases if c["expect"].get("retrieved")]
    if checked:
        total = len(checked) * args.runs
        found = total - sum(r["retrieval"] for r in checked)
        wrong = sum(r["answer"] for r in checked)
        print(f"\nRAG cases: right document {found}/{total} · wrong answer {wrong}/{total}")

    bad = [c for c in cases if results[c["id"]]["failures"]]
    for case in bad:
        r = results[case["id"]]
        first = r["failures"][0]
        print(f"\n{case['id']} {case['requirement']} failed {args.runs - r['passed']}/{args.runs}: {case['question']}"
              f"\n  seed {first['seed']}: {'; '.join(first['why'])}\n  answer: {first['answer'].splitlines()[0]}")

    worse = []
    if baseline:
        worse = [c["id"] for c in cases if results[c["id"]]["passed"] < baseline[c["id"]]["passed"]]
        better = [c["id"] for c in cases if results[c["id"]]["passed"] > baseline[c["id"]]["passed"]]
        print(f"\n{args.prompt} against {args.compare}: worse {worse or 'none'} · better {better or 'none'}")

    if args.out:
        report = {"prompt": args.prompt, "compare": args.compare, "runs": args.runs, "first_seed": args.seed,
                  "set": Path(args.set).name, "model": "simulated-1", "results": results, "baseline": baseline}
        Path(args.out).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n{'FAIL' if failed or worse else 'PASS'}")
    return 1 if failed or worse else 0


if __name__ == "__main__":
    sys.exit(main())

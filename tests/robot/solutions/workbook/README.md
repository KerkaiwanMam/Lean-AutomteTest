# ⚠️ SPOILER — reference solutions of the Robot Framework Workbook

This repository is public. Learners: do the exercise in [docs/exercises/robot/workbook.md](../../../../docs/exercises/robot/workbook.md)
first; open these files only after you have a working attempt. Instructors: notes and measured results are in
[docs/instructor/robot-workbook-keys.md](../../../../docs/instructor/robot-workbook-keys.md).

| Path | Exercise |
|---|---|
| `L1_0*.robot`, `resources/wb_*.resource` | Level 1 — syntax, variables, Secret, keywords |
| `L2_0*.robot` | Level 2 — control flow, setup/teardown, tags, timeouts |
| `L3_layers/` | Level 3 — SeleniumLibrary: locators, waits, layered architecture |
| `L4_0*.robot`, `data/`, `libraries/WorkbookData.py` | Level 4 — data-driven, LoanLab API, database |
| `L5_0*.robot`, `tools/check_keyword_calls.py` | Level 5 — flaky fixes, evidence, the dry-run gap |
| `L6_01_*.robot`, `libraries/LoanLabRules.py`, `listeners/`, `modifiers/`, `args/`, `tools/run_with_rc.py` | Level 6 — library, listener, run management, return codes |
| `team/` | Level 7 — Robocop config (not run yet), pre-commit hook, CI job, Jenkinsfile (design only) |
| `L8_parallel/`, `tools/check_overlap.py` | Level 8.1–8.4 — pabot: lock, value set, pool id, run once, ordering (run with pabot, not robot; no `workbook` tag, so nightly skips them) |
| `tools/run_n.py`, `tools/flake_rate.py` | Level 8.5 — repeat a suite N times, flake rate with a 95% Wilson interval |
| `L8_06_safety_guard.robot`, `resources/wb_safety.resource` | Level 8.6 — refuse non-practice hosts before any request |
| `tools/automate_score.py`, `tools/test_automate_score.py` | Level 8.7 — gates + break-even decision, with unit tests |

Run everything from `tests/robot` with ShopLab running and `SHOPLAB_PASS` set:

```powershell
..\..\.venv\Scripts\robot --consolecolors off -A solutions/workbook/args/nightly.args
```

These suites live outside `tests/robot/tests/`, so the course's normal `robot tests` / pabot / CI runs do not include them.

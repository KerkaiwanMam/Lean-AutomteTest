# Progress & Backlog

_Last updated: 2027-01-02 (CL-063)_

## Status
| Item | Status |
|---|---|
| Course v1.0 (22 modules) | ✅ written · structure audit 22/22 |
| M01b Test Types in Practice (supplement) | ✅ written (CL-021) + architecture §12–13 (CL-023) · 10 test types incl. Batch Process + File Interface (new topics) · structure audit 23/23 · new Playwright `file-interface.admin.spec.ts` 5 tests green · not piloted with learners · committed |
| M21b Testing AI-based Applications (supplement) + LoanLab assistant | ✅ written (CL-056) · 10 sections, 5 labs, 8 quiz questions · practice system: simulated model (no real LLM, by the user's choice) with 8 planted defects `AI-BUG-01..08` · `tests/assistant/` golden set 30 cases + `run_eval.py`: green without defects, 8/8 defects caught · unit 82, Playwright `loanlab` + `loanlab-eod` 60 green · CI step added but not run yet · not piloted with learners |
| Robot Framework Workbook + Assignments (supplement) | ✅ written (CL-024) · now 9 levels / 49 exercises / ~70 h (CL-026–CL-030): `docs/exercises/robot/workbook.md`, `robot/assignments.md` A1–A5 + Capstone, keys `docs/instructor/robot-workbook-keys.md` · solutions in `tests/robot/solutions/workbook/` run 80/80 · grader L4 10/10 LoanLab bugs · Robocop config, CI job and Jenkinsfile NOT run · not piloted · committed |
| ShopLab + reference tests | ✅ green (re-run 2027-01-01, CL-057: Playwright 179, Robot 74 with pabot ×3 and in sequence, unit 82, Newman 47 assertions) · Bug Mode 13/13 caught |
| Content workflow & scripts | ✅ set up (CL-002) |
| Fact-check queue | ✅ todo 0 of 1047 claims (CL-063): 240 verified, 14 corrected, 322 internal, 469 skip, 2 unverifiable (books not opened) |
| Fact-check rounds 1-2 | done (CL-003, CL-010): queue 105 claims, todo 0 (22 verified, 12 corrected, 10 internal, 61 skip) · references: 60 total — 46 verified, 4 partially verified, 2 superseded, 8 candidate (6 books not opened, Google flaky blog, Marick origin) |
| Content audit vs 16-chapter roadmap | ✅ done (CL-012): `docs/audit/2026-11-10-content-audit-report.md` — 149 rows: Complete 71, Partial 47, Missing 19, Needs Correction 5, Outdated 3, Misplaced 2, Duplicate 2 |
| Content gap audit vs ISTQB and work topics | ✅ done (CL-062): `docs/audit/2027-01-02-content-gap-audit.md` · P0 filled in CL-063: CTFL 60 of 64 objectives taught (was 36), CTAL-TAE 19 of 29 · job-market evidence is thin |
| Master Curriculum v2.0 | 🟡 draft for approval (CL-012): `docs/02-master-curriculum.md` — 20 chapters; content-map rows ✅ 187 · ✏️ 0 · 🆕 2 (20.B, 20.I) · 📝 0 · ⛔ 0 (after CL-063; after CL-057 was ✅ 161 · 🆕 28; after CL-056 was ✅ 151 · 📝 10; after CL-055 was ✅ 141 · 🆕 36 · 📝 12; after CL-043 was ✅ 135 · 🆕 38 · 📝 16) · audit corrections AC-01..AC-14 applied to the modules · modules not renumbered |
| LoanLab practice module | ✅ merged to `main` via PR #1 (CL-013, CL-014) · back office page + Postman folder + CI reporter on branch `feat/loanlab-officer` (CL-015) · local: unit 69, Playwright 165, Robot 51, newman 47 assertions all green · CI on `main`: 4 of 6 runs green, `playwright (2/2)` failed twice — cause not confirmed (logs need sign-in); likely the ShopLab registration avatar race fixed in CL-015 · not piloted with learners · UX/UI polish of the 6 LoanLab pages + axe a11y spec (CL-019, committed) |
| Research report: test automation at leading companies | ✅ `reports/Test automation บริษัทชั้นนำ SDET.md` + notes in `research_notes/` · sources not yet added to `references.md` |
| Freelance Pre-launch QA Kit | ✅ draft (CL-020): `freelance-qa-kit/` — 8 templates + Playwright smoke kit (18 pass / 2 skip on ShopLab) + `tcm-generator/` (CL-022: Test Coverage Matrix + step matrix → test cases, coverage, import CSV, Playwright skeletons) · mobile-safari not run · not tried on a real AI-built site · committed |
| Test Automation the (Very) Hard Way (supplement, P2) | ✅ written (CL-032): `docs/very-hard-way/` 12 lessons modelled on iximiuz "Kubernetes the (Very) Hard Way" (REF-142) · learners build `hardway` framework in Python stdlib only · checker `tools/vhw_check.py` 43 checks · solution `tests/very-hard-way/solution/` 14 tests, all checks OK · workspace built only from lesson text passes 10/10 · Bug Mode caught 5 failures (BUG-03/10/12/13) · web page `docs/very-hard-way/site/index.html` built by `build_vhw_site.py` (CL-033, CL-034) + private claude.ai artifact · lessons 02–10 end with a "same thing in Playwright and Robot" section using this repo's real test code (CL-035) · keys `docs/instructor/very-hard-way-keys.md` · Windows only (Linux/macOS not tried) · GitLab CI example not run · not piloted · committed |
| Robot Framework ทีละขั้น (supplement, P1) | ✅ written (CL-041): `docs/robot-step-by-step/` README + 9 lessons (first test → ShopLab → resource files → folders + `__init__.robot` → variable/argument files → Python library + Test Template → where-does-this-file-go guide) · runnable snapshots `tests/robot-step-by-step/step01–08/` all green (step08 9/9), exercise answers run · `audit_structure.py --rsb` checks lesson code = snapshot files · linked from overview §3/§7, M11, M12 §1, exercise pages and the learner website (artifact updated) · lesson 05 teaches `--dryrun` and every lesson ends with a "read more in the handbook" box, anchors checked by `--rsb` and the site check (CL-042) · Windows/PowerShell only · not piloted · committed |
| Learner website (whole course) | ✅ built (CL-036), replaced by the knowledge-map site in CL-051 (see the redesign row) · first version: route map of 5 levels, learner-group path highlight, 58 pages (modules, exercises, SA1–SA4, cheat sheets, templates, Very Hard Way), exams page; instructor keys left out · private claude.ai artifact · overview §3 hours set to 158 h (170 with SA) in CL-037; §7 plan reworked to 14 weeks × ~12 h = 170 h in CL-038 · Robot handbook + Field Manual linked from home, M11/M12 and Workbook as copies with identifiers replaced (`docs/site/handbook/`, `sanitize_handbooks.py`, CL-040; remaining screen, menu, field and column names replaced and the real-name table moved to a Git-ignored local file in CL-044 — claude.ai artifact updated in CL-047; its older versions in history still hold the earlier copies; phone layout of the handbooks fixed in CL-046) · not tried on a phone · committed |
| Robot handbooks inside the site | ✅ both books are pages of the course site (CL-053): 22 chapters + UG2, UG map, appendix, and 11 Field Manual sections; linked with M11–M12 and the Workbook · closed 2027-01-01: the user confirmed these two books are all there is (CL-054) |
| 3D file pages | ✅ `docs/site/file-flow.html` (CL-059, whole project) and `docs/site/robot-files.html` (CL-060, every Robot file) · built by `build_flow_pages.py` from `docs/site/flows/*.toml` · linked from the course site: home, M09, M11, M12, M18, contents, practice page (CL-061) · not tried on a real phone |
| Course site redesign ("knowledge map") | 🟡 phases 1–4 done: `docs/site/index.html` is now the new site for the whole course (CL-051): 7 tracks, 68 pages, search, flashcards, practice and exams page; the prototype folder and the first builder are gone · card data in `docs/curriculum/` (CL-050) · phase 4 (CL-052): 23 new sources, 156 flashcards, stated gaps left in M03, M14, M20, M21, M22 · phase 5 approved 2027-01-01: Chapter 3 gaps written (CL-055: M06 Linux commands, M07 REST/HTTPS/JWT/OAuth/XML + Lab 07.5, M08 §7–11 + Lab 08.4; module hours unchanged) · Ch 19 written (CL-056) · last 10 'To write' subchapters written (CL-057) → phase 5 done; not piloted with learners · plan: `docs/03-site-redesign-plan.md` |

## Open decisions for the user (from CL-013)
- ~~Merge `feat/loanlab-officer`~~ merged as PR #2 (2026-11-27), CI green on the PR and on main · if `playwright (2/2)` fails again, the `github` reporter annotations name the test
- ~~Capstone pass mark on LoanLab~~ confirmed by the user on 2026-11-28: 10 of 13 seeded bugs, same as ShopLab (CL-016)
- ~~Review the `design`-level rules~~ accepted as v1 rules on 2026-11-28 (decision delegated to Claude, CL-017)
- ~~Build a Transfer page?~~ decided not to (CL-017): LoanLab is a lending domain with no deposit accounts; Lab 6.4 uses the Back Office page instead
- ~~Appendix A vs built system~~ (CL-017): Appendix A section B stays the pre-review draft on purpose; the Ch 2 §2.5 state-transition paragraph now says it follows the draft and points to REQUIREMENTS-LOANLAB.md §4 after Lab 2.6

## Open decisions for the user (from CL-012)
- Approve the 20-chapter structure (4 chapters added to the roadmap's 16)?
- ~~Apply corrections AC-01..AC-14 to the module files?~~ done: AC-14 (CL-037, CL-038), AC-01..AC-13 (CL-043) · exam_bank exclusion lifted for all of them (CL-039, CL-043)
- ~~Build the banking practice system "LoanLab" (master curriculum Appendix A)?~~ built in CL-013
- Bibliographic data for *Designing Data & AI Sovereignty* and *Software-Architekturmuster, Antimuster und Fallstricke* (not found by title)

## Backlog from the audit (priority order)
- **P0** ~~apply AC-01..AC-14~~ done (CL-043) · ~~build LoanLab~~ done (CL-013) · confirm structure
- **LoanLab follow-ups** ~~CI~~ (CL-014) · ~~Postman~~ · ~~officer UI~~ (CL-015) · ~~Transfer~~ not built (CL-017) · ~~CI shard imbalance~~ split by project (CL-058) · run in Docker · pilot Lab 6.4, 12.4 and the banking capstone with learners
- **P1** ~~write Ch 19 (Testing AI-based Applications) labs~~ done with a simulated model (CL-056) · ~~fill Ch 3 gaps~~ done (CL-055) · ~~the 12 "📝 To write" subchapters~~ done (CL-056, CL-057)
- **P2** ~~Docker fundamentals with a real run · GitLab CI example pipeline · JSON validation and data-driven API tests in the Robot suite~~ done (CL-057) · run `.gitlab-ci.yml` on a real GitLab project (`build-image`, merge request test summary) · rename module files to the new chapter numbers

## Backlog from the gap audit (CL-062)
- **P0** ~~static testing and reviews · white-box and code coverage · estimation and prioritization · SDLC, maintenance testing, TDD/ATDD · project vs product risk · move the 🆕 drafts of `docs/02-master-curriculum.md` into the lessons · give SA4 a task for M19~~ done (CL-063) · left over: final-exam questions for the new topics
- **P1** system logs and correlation ID · Pact lab · GraphQL, WebSocket, message queue · cross-browser runs · Appium lesson · deeper performance · code and dependency scans in CI · practical assessment for M21/M21b
- **P2** see the report, section 2

## Backlog (priority order)
### P0
1. ~~Git init + first commit~~ ✅ done (CL-006): commit `372325d` on `main`, 169 files, local only — **not pushed** (no remote configured); author identity was set for that one commit only (`git config user.name/user.email` is still empty on this machine)
2. CI pipeline — **ทำงานบน Linux แล้ว (CL-008):** run `c26980a` เขียวทั้ง 5 jobs; run แรกแดงที่ `robot` (race ใน `Log Out`) แก้แล้วและยืนยันด้วย stress 8 process ×3 · run หลังแก้ `039c77d` (id 42827331070) เขียวทั้ง 5 jobs — แต่รันเขียวครั้งเดียวไม่พิสูจน์ว่าหายไม่เสถียร (run `c26980a` ก็เขียวทั้งที่โค้ดเดิม); หลักฐานจริงคือ stress 8 process ล้ม 2/2 → ผ่าน 3/3 · repo ตอนนี้เป็น **public** (ผู้ใช้เปลี่ยน) — ไฟล์เฉลย `docs/instructor/*` และ `*.solution*` เปิดสาธารณะอยู่ **ผู้ใช้ตัดสินใจเก็บ public (CL-009)** — หัวไฟล์เฉลยเปลี่ยนเป็น 'Spoiler' แล้ว
3. `docker build` of `practice-app/Dockerfile` — **done (CL-057):** image built and run on Docker 29.10 (258 MB), health check, Bug Mode, volumes, compose with both test suites · earlier note (2026-11-10, CL-004): Docker/Podman/WSL not installed on this machine, so no real image was built. Dockerfile steps were replayed natively (npm ci --omit=dev on only the COPY'd files, run with the image's env, health check, NODE_ENV=production hides hooks); `.dockerignore` added. Still to do on a machine with Docker: `docker build`, `docker run`, confirm the `node:24-alpine` tag, `wget` HEALTHCHECK, and the BUG_MODE=1 example in M16

### P1
4. ~~Fact-check round 2~~ done (CL-010). Left over: open the 6 books (REF-040..044, 047) to check bibliographic data and the Myers quote wording; get the Kuhn 2004 PDF to check the >70% figure before re-adding it; read the TMMi Model document; have a native-Thai QA reviewer read the course
5. ~~Files that labs say the instructor provides~~ ✅ done (CL-005): `flaky.spec.ts` (+ solution), `bad-checkout.spec.ts`, `pricing.csv` (+ solution), `docs/instructor/exercise-keys.md`
6. ~~Skills Assessments 1–4~~ done (CL-011): docs/assessments/ + tools/grade_suite.py + GRADING_BUGS mode + SA2 auto-checked challenge + instructor key. Left: try the grader on a Robot suite; pilot the rubrics on real learner work
7. ~~Final exam question bank~~ done (CL-018): `docs/instructor/final-exam/` 96 questions (90 + 6 in CL-057) (form = 60, pass 45) + `4. script folder/exam_bank.py` (check / stats / build --seed). Left: pilot with learners (difficulty, discrimination); add questions on the AC-01..14 topics (modules corrected in CL-043) · Ch 19 stays out on purpose: M21b is a supplement (CL-057)
8. Lab solution guides for instructors
9. Native Thai QA reviewer pass (language + practice fit)

### P2
10. Run k6 · 11. ESLint/Prettier + Robocop/Robotidy configs · 12. Firefox/WebKit/mobile projects · 13. Robot Bug Mode result table · 14. Visual baselines from CI/Docker

### แบบฝึกจาก `exercises/` ของโปรเจกต์ต้นทาง (CL-026, CL-027, CL-028)
- ✅ ชุดแนะนำ 4 ชุดเขียนใหม่เป็น Robot Workbook ระดับ 8 (8.1–8.7) พร้อม starter, เฉลย, keys — nightly 90/90 (2026-12-02) · commit `ef27842` และ push แล้ว (PR ผู้ใช้เปิดเอง)
- ✅ ชุด "ดัดแปลง" 3 ชุดเขียนใหม่บน ShopLab เป็น 3.5 (การรอ Selenium vs Browser), 3.6 (Page Object 3 แบบ), 6.6 (ย้าย Evaluate เป็น Python + parity + mutation) — nightly 116/116 (2026-12-13) · ยังไม่ commit
- เหลือ: ทดลองระดับ 8 และ 3.5 บน Linux/macOS (3.5 ยังไม่ได้ลอง bundled Chromium) · pilot กับผู้เรียน · ชุดที่ CL-026 ไม่นำเข้า (`teaching`, `pyramid`, `parity`) ไม่ทำต่อ

### คู่มือ Robot 2 เล่มจาก `docs/` ของโปรเจกต์ต้นทาง (CL-029)
- ✅ ผู้ใช้ยกเว้นกฎให้ทั้ง `docs/` (2026-12-13) · อ่านครบทั้ง handbook (INP-002) และ field manual (INP-003) · ผลประเมินอยู่ที่ `docs/audit/2026-12-13-robot-docs-import-assessment.md` (CL-029)
- ✅ ชุด A ครบ (CL-030): 3.7 XPath · 3.8 หน้าจอใหม่ + ใบรับหน้าจอ (`docs/templates/new-screen-intake.md`) · 5.5 กับดักไวยากรณ์ · 5.6 กับดักหน้างาน (`/lab` การ์ด 16–17) · 8.8 รายงานหน้าเดียว (`tools/manager_report.py`)
- ✅ ชุด B ครบ (CL-030): M07 XPath · M12 ตารางวางไฟล์ + Real-world Notes (เลือกเครื่องมือ, Robot → Playwright) · สัญญาของชื่อ keyword (1.4 + cheat sheet) · cheat sheet RF 7.x + เช็กลิสต์อัปเกรด · M18 Real-world Notes (Jenkins CSP, rerun) · เส้นทาง 90 วัน
- ✅ แผนผัง system design 6 รูป (CL-031): ภาพรวมคอร์ส · M13 เส้นทาง request · M14 ER · M15 runtime · M16 environment + stub · M18 job graph — ASCII, ตรวจกับโค้ดจริง, ยังไม่ commit
- Workbook = 49 แบบฝึก ~70 ชม. · nightly 139/139 สองรอบ (2026-12-13) · **commit แล้ว** (รวม CL-028, CL-029, CL-030)
- เหลือ: ลองบน Linux/macOS · pilot กับผู้เรียน · เพิ่ม test ให้ LL-EOD-04/06 (8.8 รายงานว่ายังไม่ครอบคลุม)

### P3
Slides, online quizzes, GraphQL/WebSocket, mobile + Appium, capstone auto-grading (see `docs/00-project-plan.md`)

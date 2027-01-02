# QA Automation Academy — Test Automation Engineer: Zero to Expert

หลักสูตร Test Automation แบบ CCNA/NetAcad (โมดูล → ทฤษฎี → แล็บ → แบบทดสอบ → Skills Assessment)
สอนหลักการทดสอบตั้งแต่พื้นฐาน, **Playwright**, **Robot Framework**, API/DB/Performance/A11y/Security testing, **การออกแบบโครงสร้าง framework** และ CI/CD — พร้อมเว็บฝึก **ShopLab** ที่สร้างขึ้นเพื่อหลักสูตรนี้โดยเฉพาะ

| เริ่มที่ | ลิงก์ |
|---|---|
| แผนงาน, ลำดับความสำคัญ, gap analysis, roadmap | [docs/00-project-plan.md](docs/00-project-plan.md) |
| ภาพรวมหลักสูตร, learning path, การประเมิน, competency matrix | [docs/01-course-overview.md](docs/01-course-overview.md) |
| คู่มือ 22 โมดูล | [docs/modules/](docs/modules/) |
| Requirement ของเว็บฝึก (ใช้ออกแบบ test) | [practice-app/REQUIREMENTS.md](practice-app/REQUIREMENTS.md) |
| Requirement ของ LoanLab — โมดูลฝึกโดเมนสินเชื่อ (มี spoiler ของ Lab 2.6) | [practice-app/REQUIREMENTS-LOANLAB.md](practice-app/REQUIREMENTS-LOANLAB.md) |
| Requirement ของผู้ช่วย LoanLab — โมเดลจำลองสำหรับฝึกทดสอบ AI (M21b) | [practice-app/REQUIREMENTS-ASSISTANT.md](practice-app/REQUIREMENTS-ASSISTANT.md) |
| Templates / Cheat sheets | [docs/templates/](docs/templates/) · [docs/cheatsheets/](docs/cheatsheets/) |
| **แบบฝึกและ Assignment** (Robot Workbook 0 → โปร, Playwright, ไฟล์เริ่มต้น, เฉลย) | [docs/exercises/](docs/exercises/README.md) |
| Skills Assessments 1–4 + grader (วัดว่า test จับบั๊กได้กี่ตัว) | [docs/assessments/](docs/assessments/README.md) · [tools/grade_suite.py](tools/grade_suite.py) |
| เฉลยบั๊กสำหรับผู้สอน | [docs/instructor/bug-catalogue.md](docs/instructor/bug-catalogue.md) |
| คลังข้อสอบ Final Exam (96 ข้อ) + เครื่องมือสุ่มชุดสอบ — ผู้สอน, spoiler | [docs/instructor/final-exam/](docs/instructor/final-exam/README.md) · [exam_bank.py](<4. script folder/exam_bank.py>) |

---

## Quick Start

**ต้องมี:** Node.js ≥ 22.13 (แนะนำ 24), Python ≥ 3.11, Git, Google Chrome

### 1) เว็บฝึก ShopLab
```bash
cd practice-app
npm ci
npm test            # unit tests: pricing, grading mode, กฎของ LoanLab, ผู้ช่วย LoanLab
npm start           # http://localhost:3000
```
- `/` ร้านค้า · `/lab` Elements Lab (15 UI patterns ที่ automate ยาก) · `/admin` back office · `/api-docs` API · `/a11y.html` หน้าฝึก accessibility
- บัญชีทดสอบ: `customer` / `Passw0rd!` · `jane` / `Passw0rd!` · `admin` / `Admin123!` · `locked` · `slow` (ดู `practice-app/src/seed-data.js`)
- Reset ข้อมูล: `curl -X POST http://localhost:3000/api/test/reset`
- **Bug Mode** (บั๊กฝังไว้ 13 ตัว): `npm run start:bugs` หรือ `POST /api/test/config {"bugMode": true}`
- Chaos: `POST /api/test/config {"latencyMs": 1000, "failureRate": 0.3}`
- Docker: `docker build -t shoplab ./practice-app && docker run --rm -p 3000:3000 shoplab`

**LoanLab** — โมดูลฝึก Retail Lending & Payment ในแอปเดียวกัน (ระบบสมมติเพื่อการเรียน ไม่ได้อ้างอิงธนาคารจริง)
- `/loanlab/` account overview → payment → payment history → transaction detail → reverse transaction · `/loanlab/officer` back office สำหรับ officer (สร้างบัญชี เปลี่ยนสถานะ เปิดสินเชื่อ) · API: `/api/loanlab/*` (ดู `/api-docs`)
- ใช้บัญชีชุดเดียวกับ ShopLab: `jane` มีสินเชื่อ 3 สัญญาพร้อมประวัติ · `admin` ทำหน้าที่ officer (reverse และรัน EOD)
- Test hooks: `POST /api/test/loanlab/accounts` (สร้างบัญชีและสินเชื่อในสถานะที่ต้องการ) · `/api/test/loanlab/business-date` · `/api/test/loanlab/eod`
- Bug Mode ใช้สวิตช์เดียวกับ ShopLab และมีบั๊กของ LoanLab อีก 13 ตัว (`LL-BUG-01` ถึง `LL-BUG-13`)
- **ผู้ช่วย LoanLab** (`/loanlab/assistant`) — ใช้โมเดลจำลอง ไม่ใช่ LLM จริง ไม่ต่ออินเทอร์เน็ต · บั๊ก 8 ตัว (`AI-BUG-01` ถึง `AI-BUG-08`) · ชุดประเมิน: `python tests/assistant/run_eval.py` (M21b)
- Reference tests: `npm run test:loanlab` ใน `tests/playwright` · `robot --outputdir results tests/loanlab` ใน `tests/robot`

### 2) Playwright (TypeScript)
```bash
cd tests/playwright
npm ci
npx playwright install chromium        # หรือใช้ Chrome ในเครื่อง: PW_CHANNEL=chrome
npm test                               # api + ui + ui-admin (start ShopLab ให้อัตโนมัติถ้ายังไม่รัน)
npm run test:bugs                      # รันกับ Bug Mode → ต้องแดง
npm run report                         # HTML report
```
PowerShell: `$env:PW_CHANNEL="chrome"; npm test`

### 3) Robot Framework
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1           # macOS/Linux: source .venv/bin/activate   ← ห้ามลืม!
pip install -r requirements.txt
rfbrowser init                         # หรือ: rfbrowser init --skip-browsers แล้วตั้ง BROWSER_CHANNEL=chrome
cd tests/robot
robot --outputdir results tests                                     # ShopLab ต้องรันอยู่
robot --outputdir results --variable BUG_MODE:True --exclude legacy tests   # Bug Mode
curl -X POST http://localhost:3000/api/test/reset
pabot --processes 4 --outputdir results --variable RESET_DATA:False --exclude legacy tests
```

### 4) อื่นๆ
```bash
newman run tests/postman/ShopLab.postman_collection.json -e tests/postman/local.postman_environment.json
k6 run tests/performance/k6-smoke-load.js
```

---

## โครงสร้าง Repository — อะไรอยู่ตรงไหน

**สัญลักษณ์:** 📖 เนื้อหาไว้อ่าน · ✍️ แบบฝึก/Assignment/ไฟล์เริ่มต้น · 🔑 เฉลย (⚠️ spoiler — repo เป็น public) · 📦 ตัวอย่างที่ผ่านแล้ว (reference suite) ให้อ่านและเรียนรู้ · 🧪 ระบบที่ใช้ฝึก · 🗂 งานจัดการโปรเจกต์/เครื่องมือผู้สอน

```
.
├── 📖 docs/                              เอกสารทั้งหมดของหลักสูตร
│   ├── 📖 modules/                       M01…M22 + M01b, M21b — เนื้อหาเรียน (ทฤษฎี, ตัวอย่าง, lab, quiz)
│   ├── 📖 cheatsheets/ · templates/      สรุปคำสั่ง · แม่แบบ test plan/case/bug report
│   ├── ✍️ exercises/                     ดัชนีแบบฝึกทั้งหมด (README.md) แยกตามเครื่องมือ
│   │   ├── robot/                        Robot Workbook 0 → โปร + Assignments A1–A5, Capstone
│   │   └── playwright/                   ดัชนีแบบฝึก Playwright (ยังไม่มี workbook แยกเล่ม)
│   ├── ✍️ assessments/                   Skills Assessment SA1–SA4 (ข้อสอบภาคปฏิบัติท้าย Level)
│   ├── 🔑 instructor/                    เฉลยผู้สอน, bug catalogue, คลังข้อสอบ Final Exam
│   ├── 01-course-overview.md · 02-master-curriculum.md · 00-project-plan.md   ภาพรวม/หลักสูตร/แผนงาน
│   └── audit/                            รายงานตรวจเนื้อหา
│
├── tests/                                โค้ดที่รันได้ — อยู่ใกล้ระบบที่ทดสอบเพราะ resource/fixture ต้องหากันเจอ
│   ├── playwright/
│   │   ├── 📦 tests/{api,ui,lab,a11y,loanlab,loanlab-eod,visual}   reference suite
│   │   ├── ✍️🔑 tests/exercises/         starter + เฉลย (*.solution.spec.ts) — เปิดด้วย EXERCISES=1
│   │   └── src/                          page objects, API client, fixtures, data, config
│   ├── robot/
│   │   ├── 📦 tests/{ui,api,db,loanlab,legacy}                     reference suite
│   │   ├── 📦 examples/                  ตัวอย่างรันแยก: ส่งและรับไฟล์ (send_files.robot)
│   │   ├── ✍️ exercises/                 ไฟล์เริ่มต้นของ Robot Workbook
│   │   ├── 🔑 solutions/                 เฉลยที่รันได้ (Lab 12.2 + workbook/)
│   │   └── resources/ · libraries/ · data/   keyword กลาง, library, ข้อมูล
│   ├── postman/ · performance/           Newman collection · k6
│
├── 🧪 practice-app/                      ShopLab + LoanLab (ระบบฝึก) และ REQUIREMENTS*.md
├── 🗂 tools/grade_suite.py               grader: วัดว่า test จับบั๊กที่ฝังไว้ได้กี่ตัว
├── 🗂 1. memory folder/ … 4. script folder/   ตามกติกาใน CLAUDE.md: change log, แหล่งอ้างอิง, ศัพท์, สคริปต์ตรวจเนื้อหา
├── 🗂 freelance-qa-kit/                  ชุดแม่แบบ + smoke test สำหรับรับงานตรวจเว็บ (แยกจากหลักสูตร)
├── 🗂 reports/ · research_notes/         รายงานวิจัยตลาด SDET และบันทึกประกอบ (input ของหลักสูตร)
├── 🗂 grading/                           ผลลัพธ์ของ grader (อยู่ใน .gitignore)
├── .github/workflows/test.yml            CI: unit → Playwright (sharded) + Robot (pabot) + Newman
└── requirements.txt                      Python deps ของ Robot Framework
```

> **อยากหาแบบฝึกของ Robot หรือ Playwright?** เริ่มที่ [docs/exercises/](docs/exercises/README.md) · **อยากรู้ว่าไฟล์ไหนเป็นเฉลย?** ดู [docs/instructor/README.md](docs/instructor/README.md) · ทุกโฟลเดอร์ที่ปนกันระหว่างแบบฝึก เฉลย และตัวอย่างมี `README.md` บอกบทบาทของตัวเอง

## หลักสูตร 22 โมดูล

| Level | Modules |
|---|---|
| 1 Foundations | [M01 Testing Fundamentals](docs/modules/M01-testing-fundamentals.md) · [M01b Test Types in Practice](docs/modules/M01b-test-types-in-practice.md) · [M02 Test Design Techniques](docs/modules/M02-test-design-techniques.md) · [M03 Process & Defects](docs/modules/M03-test-process-and-defects.md) · [M04 Agile/DevOps/Pyramid](docs/modules/M04-agile-devops-test-pyramid.md) |
| 2 Automation Foundations | [M05 Strategy & Tools](docs/modules/M05-automation-strategy.md) · [M06 Git/CLI/Env](docs/modules/M06-toolchain-git-cli.md) · [M07 Web, Locators, HTTP](docs/modules/M07-web-fundamentals-locators.md) · [M08 Programming](docs/modules/M08-programming-for-testers.md) |
| 3 Tools | [M09 Playwright Fundamentals](docs/modules/M09-playwright-fundamentals.md) · [M10 Playwright Advanced](docs/modules/M10-playwright-advanced.md) · [M11 Robot Fundamentals](docs/modules/M11-robot-framework-fundamentals.md) · [M12 Robot Advanced](docs/modules/M12-robot-framework-advanced.md) · [Robot Workbook 0 → โปร](docs/exercises/robot/workbook.md) · [M13 API & Contract](docs/modules/M13-api-testing.md) · [M14 Database & Data](docs/modules/M14-database-data-testing.md) |
| 4 Engineering | [M15 Framework Architecture](docs/modules/M15-framework-architecture.md) · [M16 Test Data & Environments](docs/modules/M16-test-data-environments.md) · [M17 Flaky & Debugging](docs/modules/M17-flaky-tests-debugging.md) · [M18 CI/CD & Reporting](docs/modules/M18-ci-cd-reporting.md) · [M19 Non-functional](docs/modules/M19-non-functional-testing.md) |
| 5 Expert | [M20 Strategy & Leadership](docs/modules/M20-quality-strategy-leadership.md) · [M21 AI-Assisted Testing](docs/modules/M21-ai-assisted-testing.md) · [M21b Testing AI-based Applications](docs/modules/M21b-testing-ai-applications.md) · [M22 Capstone & Career](docs/modules/M22-capstone-and-career.md) |

## ผลการตรวจสอบ (verified 2026-11-10, Windows 11, Chrome)

| Suite | Normal mode | Bug Mode |
|---|---|---|
| Unit (`node:test`) | 12/12 ✅ | – |
| Playwright api + ui + ui-admin | 110/110 ✅ (incl. setup) | 30 failed — **ครบทั้ง 13 BUG-IDs** ✅ |
| Playwright visual (opt-in) | 3/3 ✅ หลังสร้าง baseline | การ์ด visual ถูกจับได้ ✅ |
| Robot Framework (Browser, Requests, Database, Selenium) | 45/45 ✅ · pabot ×4: 44/44 ใน 32 วินาที (จาก 93) | guard tests fail ตามคาด ✅ |
| Newman | 29/29 assertions ✅ | – |

> ไม่มีชื่อหรือข้อมูลจริงจากโปรเจกต์ต้นทางในหลักสูตรนี้ · ShopLab เป็นแอปฝึกที่สร้างขึ้นใหม่ทั้งหมด ไม่ใช่ร้านค้าจริง

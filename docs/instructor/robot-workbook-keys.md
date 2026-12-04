# ⚠️ Spoiler — Instructor Keys: Robot Framework Workbook และ Assignments

> **repo นี้เป็น public — ไฟล์นี้อ่านได้ทั่วไป** บอกผู้เรียนให้ลองทำเองก่อนเปิด (หรือแจก repo ที่ตัด `docs/instructor/` และ `tests/robot/solutions/` ออก) · ผลที่วัดได้: Windows 11, Chrome (headless), Robot Framework 7.5.1, SeleniumLibrary 6.9.0, RequestsLibrary 0.9.7, DatabaseLibrary 2.5.0, DataDriver 1.11.2, 2026-11-29

เฉลยที่รันได้อยู่ใน `tests/robot/solutions/workbook/` · รันทั้งชุด (จาก `tests/robot`, ShopLab เปิดอยู่):

```powershell
$env:SHOPLAB_PASS = "<practice password จาก practice-app/src/seed-data.js>"
..\..\.venv\Scripts\robot --consolecolors off -A solutions/workbook/args/nightly.args
```

**ผลที่วัดได้ (2026-12-02, หลังเพิ่มระดับ 8):** nightly 90 test ผ่าน 90 (49 วินาที) · `--dryrun` ทั้ง `solutions/workbook` 123/123 (รวมชุด pabot ที่ไม่อยู่ใน nightly) · `check_keyword_calls.py` 47 ไฟล์ 0 จุด · **(2026-11-29):** nightly 80 test ผ่าน 80 · `--dryrun` 80/80 · `check_keyword_calls.py` 35 ไฟล์ 0 จุด · ชุด UI ระดับ 3 รัน 5 รอบติด 12/12 ทุกรอบ (~34 วินาทีต่อรอบ) · ชุดแก้ flaky `--randomize tests` 5 รอบผ่านทุกรอบ และทุก test ผ่านเมื่อรันเดี่ยว

**Grader กับเฉลย** (`tools/grade_suite.py`, ShopLab สะอาดต่อบั๊กหนึ่งตัว):

| ชุด | บั๊กที่เปิด | ผล |
|---|---|---|
| L4_01 + L4_02 (decision table + API) | LL-BUG-01..09, LL-BUG-13 | baseline เขียว · **10/10** |
| L1_04 + L2_01 + L2_04 | BUG-01, BUG-05, BUG-13 | baseline เขียว · **3/3** |

---

## ระดับ 0

**0.2** (1) ดู report.html ส่วน Summary (2) log.html → Test Execution Log เรียงตามเวลา หรือ Statistics by Suite (3) ขยาย test ใน log.html ดูเวลาของแต่ละ keyword (4) ขยาย `GET On Session` ของ RequestsLibrary — log บอก URL และ params (5) `output.xml` เพราะสร้าง report/log ใหม่ได้ด้วย `rebot` แต่กลับทางไม่ได้

**0.3** ปกติ = 0 · `--variable SHIPPING_FEE:99` = **2** (test "Python Expressions Need No Keyword" ได้ 205 แทน 107 และ "Command Line Wins" ได้ 99 แทน 50 — สองตัวพังเพราะค่าเดียวกัน) · `--nosuchoption` = **252** (ตรวจบน RF 7.5.1)

## ระดับ 1

**1.1** → `solutions/workbook/L1_01_fixed_syntax.robot` · จุดผิดทั้ง 5 ตามที่ RF 7.5.1 รายงานใน `--dryrun`: (1) `Resource ../...` เว้นวรรคเดียว = cell เดียว → "Non-existing setting" (2) `${id}= Get Product Id By Sku ${SKU}` เว้นวรรคเดียว → ทั้งบรรทัดเป็นชื่อ keyword (3) argument บรรทัดถัดไปไม่มี `...` → กลายเป็นการเรียก keyword `expected_status=200` (4) `//` ไม่ใช่ comment (5) `*** Keyword ***` แบบเอกพจน์ = WARN deprecated · ข้อสังเกต: ข้อ (1) ทำให้ keyword ทุกตัวจาก resource หาไม่เจอ ผู้เรียนมักแก้ปลายเหตุก่อน — ให้สอนว่าอ่าน error **บรรทัดแรก** ก่อน

**1.2** → `L1_02_variables.robot` · จุดที่ต้องดู: test ที่ตรวจ `${RUN_ID}` ข้าม test พึ่งลำดับโดยตั้งใจ (สาธิต scope=SUITE) — ให้ผู้เรียนบอกได้ว่าทำไมในงานจริงไม่ควรทำแบบนี้ (ขัดกับกติกา "test รันเดี่ยวได้") และเมื่อไรจึงยอมรับได้ (ค่าที่ Suite Setup สร้าง)

**1.3** → `L1_03_secret_login.robot` · ผลที่วัดได้: แบบตรงไปตรงมา (Secret → `.value` → `POST On Session`) **หลุด 1 ครั้ง** ใน `output.xml` จาก request body ที่ RequestsLibrary log ไว้ · แบบเฉลย (ปิด log level รอบเดียวด้วย `Set Log Level NONE` + `TRY/FINALLY`) **0 ครั้ง** ในทั้ง 3 ไฟล์ · ระวัง: อย่าเขียนรหัสผ่านตัวอย่างใน `Documentation` ของ suite — ผมเคยพลาดเอง และนั่นคือจุดเดียวที่ค้นเจอในรอบแรก · test รหัสผิดใช้ user ใหม่: รหัสผิด 5 ครั้งติด = lock (REQ-AUTH-05) ระหว่างทำเฉลย บัญชี `customer` ถูก lock จริงจากการรันซ้ำ (HTTP 423) จนต้อง reset ShopLab

**1.4** → `L1_04_keywords.robot` + `resources/wb_quote.resource` · Grader: BUG-01 ถูกจับโดย "Exactly The Threshold Ships Free"

## ระดับ 2

**2.1** → `L2_01_loops.robot` · BUG-05 ถูกจับโดย "FOR IN RANGE Walks Every Page" (`List Should Not Contain Duplicates`)

**2.2** → `L2_02_while_try.robot` · `WHILE ... limit=3 on_limit_message=...` ใช้ได้ใน RF 7.5.1 (ตรวจแล้ว: เกิน limit = FAIL พร้อมข้อความที่ตั้ง, `on_limit=pass` = PASS) · คำตอบ "ถ้าจับทุกอย่างเสียอะไร": error ที่ไม่ได้คาด เช่น 401 จาก session หลุด จะถูกกลืนแล้ว test ไปพังที่อื่นด้วยข้อความที่ไม่เกี่ยว

**2.3** → `L2_03_setup_teardown.robot` · ลำดับที่ log ได้จริง: ORDER 1 (suite setup) → 2 (test setup) → 3 (body) → 4 (test teardown) ต่อ test · ORDER 5 (keyword teardown) เกิดหลัง keyword fail · ORDER 6 (suite teardown) ท้ายสุด

**2.4** → `L2_04_tags_skip.robot` · ผลที่วัดได้:

| คำสั่ง | ผล | rc |
|---|---|---|
| `--include smoke` | 1 test ผ่าน | 0 |
| `--include "api AND REQ-AUTH-03"` | 1 test ผ่าน (แบบไม่มีช่องว่าง RF 7.5.1 เตือนเรื่อง RF 8) | 0 |
| `--exclude slow` | 4 ผ่าน | 0 |
| `--variable TARGET_ENV:production` | 4 ผ่าน 1 skip | 0 |
| `--skip known-issue` | 4 ผ่าน 1 skip | 0 |

`--skip` ยังแสดง test ในรายงานเป็น SKIP ส่วน `--exclude` ตัดออกจากรายงานไปเลย (User Guide §3.2.2) · SKIP ไม่ถูกนับใน rc — rc นับเฉพาะ test ที่ FAIL

**2.5** → `L2_05_timeouts_names.robot` · ผลการทดลองบน RF 7.5.1: `Run Keyword And Expect Error` **ไม่ดัก** keyword timeout (test FAIL ด้วย "Keyword timeout 1 second exceeded.") แต่ `TRY/EXCEPT` รอบ keyword ที่มี `[Timeout]` **ดักได้** · การเรียกชื่อกำกวมให้ "Multiple keywords with name 'Base Url Of Environment' found." และ `--dryrun` ตรวจชื่อนี้แม้อยู่ใน `Run Keyword And Expect Error` → ห่อด้วย user keyword ที่ติด tag `robot:no-dry-run` (User Guide §3.5.6)

## ระดับ 3

**3.1** → `L3_layers/tests/L3_01_locators.robot` + `locators/*.resource` · ตัวเลขที่ test พิสูจน์: `contains(text(),"Testing")` = 3, `normalize-space()="Agile Testing"` = 1 · ต่อยอด `27" 4K Monitor`: XPath 1.0 ไม่มี escape ให้ใช้ `concat('27', '"', ' 4K Monitor')` หรือเลือกการ์ดจาก `data-sku="ELEC-004"` ซึ่งเป็น attribute ที่ตั้งไว้เพื่อ test

**3.2** → `L3_02_waits.robot` + `pages/lab_keywords.resource` · `Sleep` มีที่เดียวคือ `core/waits.resource` ใน `Wait Until Count Is Stable` พร้อม `reason=` · 5 รอบติดผ่าน

**3.3** → `core/waits.resource`, `core/elements.resource` · test "Missing Product Gives A Message That Says What To Check" พิสูจน์ข้อความกรณี 0 matches

**3.4** → ทั้งโฟลเดอร์ `L3_layers/` · จุดที่ผู้เรียนมักพลาด:
- import SeleniumLibrary ในหลายไฟล์ด้วย argument ต่างกัน → Robot เตือนและใช้ชุดแรกเงียบๆ · เฉลยแก้ด้วย `core/selenium.resource` ไฟล์เดียวที่ import library และ `core/timeouts.resource` ที่เป็นตัวแปรล้วน (ต้อง import ก่อน library เพราะ argument `timeout=${DEFAULT_TIMEOUT}` ถูกอ่านตอน import)
- ตั้งชื่อ keyword ช่วยซ้ำกับ library (เช่น `Append To List` ชนกับ Collections) — เฉลยรุ่นแรกของผมมีจุดนี้และแก้แล้ว
- "เพิ่มหน้าจอใหม่ต้องแตะกี่ไฟล์": locator 1 + page keywords 1 + test 1 (+ flow ถ้ามีลำดับร่วม)

## ระดับ 4

**4.1** → `L4_01_payment_rules_data_driven.robot` + `data/payment_rules.csv` + `libraries/WorkbookData.py` · คำตอบเรื่อง `--include R4`: Robot กรอง tag ก่อน DataDriver สร้าง test ทำให้ placeholder (ไม่มี tag R4) ถูกตัดทิ้งก่อน — RF 7.5.1 ตอบ "contains no tests matching tag 'R4'" · ทางแก้ที่ DataDriver บอกไว้ในเอกสารของมันเอง: option `include=` → เฉลยใช้ `--variable ROWS:R4` · ผล: `ROWS:R4` = 2 test, `"ROWS:R1 OR R2"` = 2 test, `SUITE_PROFILE:full` = 10 test (ปกติ 9 ผ่าน 1 skip)

**4.2** → `L4_02_loanlab_api.robot` · ข้อ 5: field `ref` คือเลขรายการ `PM-...` ส่วน `reference` คือเลขอ้างอิงของคำขอ reverse (null ในรายการชำระ) — เฉลยรุ่นแรกของผมเดาชื่อผิดและ test พัง เป็นตัวอย่างที่ดีว่าทำไมต้องอ่าน response จริง

**4.3** → `L4_03_db_checks.robot` · `database=file:<path>?mode=ro uri=${True}` — ทดลองแล้ว UPDATE ถูกปฏิเสธด้วยข้อความ "readonly" · DatabaseLibrary 2.5 เตือนว่า `Row Count Is 0` deprecated ให้ใช้ `Check Row Count    <sql>    ==    0`

**4.4** ดูตาราง grader ด้านบน · บั๊กที่ชุด API จับไม่ได้โดยธรรมชาติคือ LL-BUG-10..12 (ต้องคุม business date และรัน EOD) — เป็นเนื้อหาของ Capstone

## ระดับ 5

**5.1** → `L5_01_flaky_fixed.robot` · ตารางสาเหตุอยู่ใน `Documentation` ของไฟล์ · ผลรัน starter แบบสุ่ม 3 รอบ: รอบละ 2–3 test ไม่ผ่าน คนละชุดกัน (เป็นสิ่งที่ starter ตั้งใจให้เห็น) · หลังแก้: 5 รอบผ่าน, `-t` ทีละตัวผ่านทั้ง 5

**5.2** (1) keyword รอของ library (2) `Wait Until Keyword Succeeds` กับ keyword ที่ **อ่าน** อย่างเดียว (3) `WHILE ... limit=` (4) **ห้าม retry** — การชำระมีผลข้างเคียง retry อาจตัดเงินซ้ำ ให้ตรวจผลแล้ว fail พร้อมหลักฐาน (5) `FOR ... IN RANGE` ที่เปลี่ยนวิธีแต่ละรอบ (handbook บท 12) · `Ensure Cart Contains` อยู่ใน `L5_01_flaky_fixed.robot`

**5.3** → `L5_03_evidence.robot` · ได้ภาพ `evidence/<test>/search-<term>.png` ครบ 3 เคสรวม "zzz-none" · ภาพ debug ตอน fail ไปที่ output folder ผ่าน `run_on_failure` ใน `core/selenium.resource`

**5.4** → `L5_04_dryrun_guarded.robot` + `tools/check_keyword_calls.py` · ผลที่วัดได้: starter `--dryrun` ผ่าน (rc 0) · checker เจอ `Get Prodcut Id By Sku` ใน EXCEPT (rc 1) · checker กับเฉลยทั้งหมด 35 ไฟล์ 0 จุด · ชื่อที่อยู่ในตัวแปร (`Price Shuold Be Positive`) checker ตั้งใจไม่ตรวจ — ต้องอุดด้วย `Keyword Should Exist`

## ระดับ 6

**6.1** → `libraries/LoanLabRules.py` + `L6_01_python_library.robot` · Robot แปลง `"300"` เป็น `Decimal` และ `"2026-01-09"` เป็น `date` จาก type hint · ทุกค่าขอบตรงกับ API

**6.2** → `listeners/ResultSummary.py` · ข้อผิดพลาดสองข้อที่ผมเจอเองตอนทำเฉลย (ใช้สอนได้): (1) อ่าน `${OUTPUT DIR}` ใน `close()` → "RobotNotRunningError: Cannot access execution context" ต้องอ่านตอนเริ่ม suite (2) พิมพ์สัญลักษณ์ ✗ บน console Windows (cp1252) → `UnicodeEncodeError` ใน listener

**6.3** → `args/smoke.args`, `args/nightly.args`, `modifiers/SelectRequirements.py` · option ที่วางหลัง `-A` ถูกอ่านเป็น path เพราะไฟล์ argument จบด้วย path ของข้อมูล (ทดลองแล้ว: "File or directory to execute does not exist") → วาง option ก่อน `-A` · modifier กับ `REQ-NOPE-99` หยุดการรันด้วย "No test covers requirement(s): REQ-NOPE-99"

**6.4** ทดลองแล้วบน RF 7.5.1: `--output results/x/output.json` เขียน JSON · `--rerunfailed output.json` รับ JSON ได้ · `rebot --merge` รวม JSON สองไฟล์ได้ · Libdoc สร้าง HTML ของทั้ง library และ resource

**6.5** → `tools/run_with_rc.py` · ทดลองแล้ว: ปกติ rc 0 → exit 0 · `--variable SHIPPING_FEE:99` rc 2 → exit 1 (FAILED) · `--nosuchoption` rc 252 → exit 2 (BROKEN)

## ระดับ 7

**7.1** → `team/robocop.toml` — **ยังไม่ได้รันกับ Robocop จริง** (ไม่ได้ติดตั้งใน venv ของคอร์ส) ข้อมูลคำสั่งและรูปแบบ config มาจาก robocop.dev (REF-128) · เอกสารที่อ่านไม่ได้พูดถึง Robotidy ดังนั้นอย่าสอนว่า "Robotidy ถูกรวมเข้า Robocop แล้ว" จนกว่าจะตรวจกับ release notes ของ Robocop

**7.2** → `team/pre-commit` · ทดลองแล้ว: กับ `solutions/workbook` = OK · กับ `exercises/L5_dryrun_hole.robot` = FAILED ที่ด่าน 2 · ด่าน 3 ข้ามเมื่อไม่มี Robocop

**7.3** → `team/robot-workbook-job.yml` (ไม่ได้รันบน GitHub) และ `team/Jenkinsfile` (แบบฝึกออกแบบ ไม่เคยรัน — คอร์สไม่มี Jenkins)

**7.4** ปัญหาใน `exercises/L7_review_me.robot` (ควรเจออย่างน้อย 10):
1. รหัสผ่าน admin ฮาร์ดโค้ดใน `*** Variables ***`
2. `${TIMEOUT}    30` ไม่มีหน่วยและไม่มีเหตุผล และไม่ได้ใช้
3. ชื่อ test `Test 1`, `Products`, `Export` ไม่บอกพฤติกรรม
4. URL ฮาร์ดโค้ด ไม่อ่านจาก variables
5. XPath แบบตำแหน่งเต็ม `/html/body/main/div/form/div[1]/input`
6. `Input Text` กับรหัสผ่าน → หลุดใน log (ใช้ `Input Password`)
7. `contains(text(),'Log')` กว้างเกิน
8. `Sleep 5` แทนการรอสัญญาณ
9. `Page Should Contain admin` ตรวจหลวม (คำว่า admin อาจอยู่ที่อื่นบนหน้า)
10. `Close Browser` อยู่ท้าย test ไม่อยู่ใน teardown → fail แล้ว browser ค้าง
11. `Run Keyword And Ignore Error` แล้ว `Log no orders` = กลืน error ทุกชนิด (anti-pattern 8–9)
12. ข้อมูลทดสอบฮาร์ดโค้ดซ้ำ 3 ชุดแทน template/data-driven
13. query string ใน path แทน `params=`
14. `Pass Execution` เมื่อ export ใช้ไม่ได้ = PASS เงียบๆ ควร SKIP พร้อมเหตุผล หรือ FAIL
15. `Fail    Error` ข้อความไม่บอกอะไร และทำให้ test fail ทุกครั้งที่ export ใช้ได้
16. `Common Keyword` 5 argument ชื่อ `${a}`…`${e}` ไม่มี documentation และรวมหลายหน้าที่
17. ไม่มี tag, ไม่มี `[Documentation]`, ไม่มี teardown

**7.5** สาเหตุที่วัดได้ (suite 1.4, RequestsLibrary 0.9.7): `POST On Session` 15 ครั้ง (body ของ login และ response ของ `Create Test User`) + `Create Dictionary` 5 ครั้ง (body ของ login ตอนสร้าง) · ทั้งชุด nightly เจอรหัสผ่านฝึก 183 ครั้ง ยกเว้น suite 1.3 ที่เป็น 0 · ไม่ได้แก้ `resources/api/shoplab_api.resource` เพราะ suite อ้างอิงอื่นของคอร์สใช้อยู่ — เป็นงานแยกที่ควรตัดสินใจกับทีม

## ระดับ 8

ผลที่วัดได้: Windows 11, Python 3.13, Robot Framework 7.5.1, robotframework-pabot 5.2.2, 2026-12-02 · รันทุกคำสั่งจาก `tests/robot` ใน venv ที่ activate แล้ว · ลบ `results/l8-state/` ก่อนทุกรอบ · pabot เขียน `.pabotsuitenames` ลงโฟลเดอร์ที่รัน (ใส่ใน `.gitignore` แล้ว)

**8.1** (`exercises/L8_parallel/split`, เวลาจากบรรทัด `Elapsed time` ของ pabot, วัด 2 รอบ)

| คำสั่ง | เวลา | ในอุดมคติ | ทำไม |
|---|---|---|---|
| `robot` | 16.7 วินาที (นาฬิกาจริง) | 16 | 8 test × 2 วินาที |
| `pabot --processes 2` | 13.0–13.4 | 8 | long_suite (8 วินาที) อยู่ process เดียว อีก process รัน suite สั้นทั้ง 4 |
| `pabot --processes 4` | 10.5–10.6 | 8 | **คอขวดคือ long_suite** เพิ่ม process แล้วไม่ช่วย เพราะ pabot แบ่งทีละ suite |
| `pabot --processes 4 --testlevelsplit` | 7.5–8.1 | 4 | แบ่งทีละ test แล้วงานกระจายเท่ากัน |
| `pabot --processes all --testlevelsplit` | 5.2–5.7 | 2 | 8 process พร้อมกัน |

ส่วนต่างจากอุดมคติ (~2–3 วินาที) คือต้นทุนเริ่ม process ของ robot ทุกตัวและการรวมผล — จุดที่ควรให้ผู้เรียนพูดได้: test ยิ่งสั้น ต้นทุนนี้ยิ่งกินสัดส่วน และ `--testlevelsplit` ทำให้ suite setup รันซ้ำทุก process (โยงไป 8.4)

**8.2** → `solutions/workbook/L8_parallel/shared_locked/` + `resources/parallel.resource` (`Bump Counter Safely`)
- starter: `robot` = 15 · `pabot --processes 3 --testlevelsplit` 3 รอบ = **7, 5, 5** (ค่าที่ได้เปลี่ยนทุกรอบ — ใช้สอนว่า race condition ไม่ให้ผลซ้ำ)
- เฉลย: 15 ทั้ง 3 รอบ · 6.98–7.40 วินาที (ยังขนานอยู่ เพราะ lock ครอบเฉพาะช่วงอ่าน-เขียน 0.05 วินาที)
- ข้อ 4 (lock ที่ไม่ปล่อย) — **เอกสาร PabotLib ไม่ได้บอก ผลนี้มาจากการทดลอง:** แบบ `--testlevelsplit` test ที่รอ lock ได้ lock ทันทีที่ process ของ test ที่ fail จบ · แบบแบ่งตาม suite: suite ที่จับ lock แล้ว fail ยังมี test ถัดไป `Sleep 6s` ใน process เดียวกัน → suite ที่รอ lock ใช้เวลา 6.0 วินาที (รอ ~5 วินาทีจน process แรกจบ) สรุปที่ใช้สอน: lock ค้างจนกว่า process ที่ถือจะจบ ไม่ใช่จนกว่า test จะจบ จึงต้องปล่อยใน `FINALLY`

**8.3** → `L8_parallel/accounts/`, `valueset.dat`, `tools/check_overlap.py` · รันเฉลยด้วย `pabot --pabotlib --resourcefile solutions/workbook/L8_parallel/valueset.dat --processes 3 --testlevelsplit solutions/workbook/L8_parallel/accounts`
- starter (3 process): `check_overlap.py` เจอการทับกัน 4 คู่ใน 6 ครั้งที่ใช้ (วัด 3 รอบ: 4, 3, 4) · rc 1
- เฉลย: `tester_01` 3 ครั้ง `tester_02` 3 ครั้ง ทับกัน 0 ทั้ง 3 รอบ · 6.6–6.8 วินาที — test ที่สามรอจนมีบัญชีว่าง
- ต่อยอด `pool/ports.robot` (3 process, 6 test): พอร์ต 9222/9223/9224 ใช้ 2 ครั้งต่อพอร์ต ทับกัน 0
- **ข้อผิดพลาดที่ผมเจอเองตอนทำ (ใช้สอนได้):** log การใช้บัญชีเขียนด้วย `open("a")` ธรรมดา รอบแรก 6 test ได้ 3 บรรทัด — บน Windows การ append จากหลาย process พร้อมกันทับกันได้ ตัวช่วย `append_line` ใน `libs/counter.py` จึงใช้ lock file (`O_EXCL`) และต้องรับ `PermissionError` ด้วย (Windows คืนค่านี้ระหว่างลบ lock เก่า) หลังแก้ 6 process × 20 รอบได้ 6 บรรทัดทุกรอบ — ข้อนี้คือ 8.2 ในอีกรูปหนึ่ง

**8.4** → `L8_parallel/once/`, `L8_parallel/order/`, `order.txt`
- once: starter `pabot --processes 4 --testlevelsplit` = 4 บรรทัด (2 รอบ) · เฉลย = setup 1 teardown 1 ทั้งแบบ pabot (2 รอบ) และ `robot` · **กับดักที่วัดได้:** ส่ง `Append Line    ${SETUP_LOG}    seeded` ให้ `Run Setup Only Once` ตรง ๆ บน Windows ได้ `OSError: [Errno 22] Invalid argument: 'C:UsersQAi_...'` — backslash ใน path หายเพราะ argument ถูกแปลงอีกรอบ เฉลยจึงห่อเป็น keyword ไม่มี argument (`Seed Reference Data`)
- order: starter `robot` ผ่าน (เพราะชื่อไฟล์ `01_` มาก่อน `02_`) · `pabot --processes 2` fail 3/3 รอบ ด้วย `Variable '${ORDER_ID}' not found.` · เฉลย `--ordering order.txt` ผ่าน 3/3 (4.3 วินาที) · ไม่ใส่ ordering: reader fail ด้วยข้อความที่บอกวิธีแก้
- ชื่อ suite ใน ordering: ไฟล์ `01_writer.robot` ได้ชื่อ `01 Writer` (ทดลองบน RF 7.5.1: `01_single.robot` → "01 Single", `02__double.robot` → "Double") — รุ่นแรกของเฉลยผมเขียน `Order.Writer` แล้ว pabot แจ้งว่า item ใน ordering ไม่ตรงและข้ามไป (ไม่ fail) จึงต้องดูข้อความ "The ordering file contains ... items that are not included" ทุกครั้ง
- ข้อ 3 คำตอบที่คาด: suite ที่พึ่งกันรันเดี่ยวไม่ได้ (ขัดกติกาของ workbook) รันสุ่มลำดับไม่ได้ และ `#WAIT` ทำให้ทุก process หยุดรอ → ยอมใช้เมื่อขั้นตอนแพงมากและทำซ้ำไม่ได้จริง (เช่น สร้าง environment) และต้องเขียนเหตุผลไว้

**8.5** → `tools/run_n.py`, `tools/flake_rate.py` · 20 รอบ `--randomize tests`:

| test (starter `L5_flaky.robot`, 117 วินาที) | fail | อัตรา (95% Wilson) | กลุ่ม |
|---|---|---|---|
| Cart Has One Item | 15/20 | 75% (53–89%) | FLAKY — ข้อความ fail 2 แบบ: ตะกร้ามี 2 ชิ้น / ว่าง ตามลำดับที่สุ่มได้ |
| Flaky Dependency Answers | 10/20 | 50% (30–70%) | FLAKY — 500 ทุกครั้งที่พัง |
| Slow Endpoint Is Fast Enough | 20/20 | 100% (84–100%) | stable-fail — timeout 1 วินาที กับ delay 1.5 วินาที ไม่ใช่ flaky |
| Retry Until The Cart Has Two Items | 0/20 | 0% (0–16%) | stable-pass — **แต่ผิด** (retry action ที่มีผลข้างเคียง) |
| Add One Item | 0/20 | 0% (0–16%) | stable-pass |

เฉลย 5.1 (60 วินาที): ทั้ง 5 test 0/20 (0–16%) · ประเด็นสอน: (1) 0/20 ยังมีขอบบน 16% (2) การวัดอัตราหาไม่เจอ test ที่ "ผ่านเสมอแต่ผิด" — ยังต้อง review ตาม 5.1 · Wilson ตรวจกับ NIST §7.2.4.1 (REF-133) และตัวอย่าง 6/20 → 15–52% คำนวณซ้ำด้วยมือแล้ว

**8.6** → `resources/wb_safety.resource` + `L8_06_safety_guard.robot` · 10 test ผ่าน · `--dryrun` ผ่าน · `--variable BASE_URL:https://shop.example.com` → suite setup fail, 0 ผ่าน 10 fail และไม่มีคำขอออกไป · เคสเทียบ "ไม่มีด่าน" บน Windows 11 ได้ `ConnectTimeout` หลัง 2 วินาที ไม่ใช่ `ConnectionError` (รุ่นแรกของเฉลยคาด `*ConnectionError*` แล้วพัง) จึงใช้ pattern `*Connect*`

**8.7** → `tools/automate_score.py` + `tools/test_automate_score.py` · `python -m unittest discover -s solutions/workbook/tools -p "test_*.py"` = 9 test ผ่าน · ผลกับ `candidates.csv`: regression ชำระเงิน = automate (12 รอบ, 1.5 เดือน) · decision table LoanLab = automate (11 รอบ, 2.8 เดือน) · ตรวจความสวยงาม = manual (oracle) · หน้าโปรโมชัน = wait-until-stable · login OTP = blocked · รายงานสิ้นปี = manual-review-later (15 รอบ = 187.5 เดือน) · ผลบน console ตั้ง UTF-8 เอง เพราะชื่อเคสเป็นภาษาไทย (บทเรียนเดียวกับ 6.2)

---

## Assignments — หมายเหตุการให้คะแนน

- **A1** บั๊ก API ในขอบเขต: BUG-03 (search ตัวพิมพ์), BUG-04 (sort ราคาแบบข้อความ), BUG-05 (pagination), BUG-10 (จำนวนเกิน 10), BUG-13 (ข้อความ login บอกว่ามีผู้ใช้) — ทุกตัวจับได้จาก API ตาม [bug-catalogue.md](bug-catalogue.md)
- **A2** BUG-01 ต้องเห็นจากหน้าตะกร้า (สรุปค่าส่ง) · BUG-11 ใช้บัญชี `locked` ที่ seed ไว้ · BUG-13 ดูข้อความบนหน้า login
- **A3** ชุดอ้างอิงจับได้ 10/10 · ส่วนฐานข้อมูลให้คะแนนจากการรันปกติ (grader ใช้ data folder ชั่วคราว)
- **A4–A5** ไม่มี grader — ใช้เกณฑ์ในเอกสาร assignment และให้ผู้เรียนสาธิต
- **Capstone** เกณฑ์ ≥ 10/13 เท่ากับ capstone LoanLab ของคอร์ส · ยังไม่มีชุดอ้างอิง Robot แบบ SeleniumLibrary ที่วัดกับ `--bugs loanlab` ครบ 13 ตัว (ชุด Robot เดิม `tests/robot/tests/loanlab/` ใช้ Browser library)

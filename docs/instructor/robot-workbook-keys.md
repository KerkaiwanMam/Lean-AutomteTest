# ⚠️ Spoiler — Instructor Keys: Robot Framework Workbook และ Assignments

> **repo นี้เป็น public — ไฟล์นี้อ่านได้ทั่วไป** บอกผู้เรียนให้ลองทำเองก่อนเปิด (หรือแจก repo ที่ตัด `docs/instructor/` และ `tests/robot/solutions/` ออก) · ผลที่วัดได้: Windows 11, Chrome (headless), Robot Framework 7.5.1, SeleniumLibrary 6.9.0, RequestsLibrary 0.9.7, DatabaseLibrary 2.5.0, DataDriver 1.11.2, 2026-11-29

เฉลยที่รันได้อยู่ใน `tests/robot/solutions/workbook/` · รันทั้งชุด (จาก `tests/robot`, ShopLab เปิดอยู่):

```powershell
$env:SHOPLAB_PASS = "<practice password จาก practice-app/src/seed-data.js>"
..\..\.venv\Scripts\robot --consolecolors off -A solutions/workbook/args/nightly.args
```

**ผลที่วัดได้ (2026-12-13, หลังเพิ่ม 3.5, 3.6, 6.6):** nightly 116 test ผ่าน 116 สองรอบ (~75 วินาทีรวมเปิด browser, `BROWSER_CHANNEL=chrome`) · `--dryrun` ของไฟล์ใหม่ทั้งหมด (starter + เฉลย) 45/45 · Browser library 21.0.0, Chrome ที่ติดตั้งในเครื่อง · **(2026-12-02, หลังเพิ่มระดับ 8):** nightly 90 test ผ่าน 90 (49 วินาที) · `--dryrun` ทั้ง `solutions/workbook` 123/123 (รวมชุด pabot ที่ไม่อยู่ใน nightly) · `check_keyword_calls.py` 47 ไฟล์ 0 จุด · **(2026-11-29):** nightly 80 test ผ่าน 80 · `--dryrun` 80/80 · `check_keyword_calls.py` 35 ไฟล์ 0 จุด · ชุด UI ระดับ 3 รัน 5 รอบติด 12/12 ทุกรอบ (~34 วินาทีต่อรอบ) · ชุดแก้ flaky `--randomize tests` 5 รอบผ่านทุกรอบ และทุก test ผ่านเมื่อรันเดี่ยว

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
- ข้อ 5 (สัญญาของชื่อ) → ตัวอย่างอยู่ใน `tests/robot/resources/api/shoplab_api.resource`: `Find Product Id By Sku` คืน `${None}` · `Get Product Id By Sku` เรียก Find แล้ว fail ด้วย "Product X not found: ... Check the SKU in the test data, then whether the seed data was reset." · ทดลอง 2026-12-13: BOOK-001 เจอ · NOPE-999 → Find = None, Get = fail · `BOOK-00` → None (ค้นแบบ search คืน BOOK-001 ด้วย แต่เทียบ SKU ตรงตัว) · ผู้เรียนที่เขียน `Get` ซ้ำตรรกะการค้นแทนการเรียก `Find` = ยังไม่ผ่านข้อนี้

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

**3.5** → `L3_waits/sel_waits_fixed.robot`, `L3_waits/pw_waits_fixed.robot` · ผล starter ที่วัดได้ (3 รอบ ผลเหมือนกันทุกรอบ, 2026-12-13):

| เคส | SeleniumLibrary | Browser library | เหตุผลที่ควรได้จากผู้เรียน |
|---|---|---|---|
| A ไม่รอ / ใช้ assertion operator | FAIL `but it was ''` | **FAIL** `Text '' (str) should be ...` | Selenium อ่านทันที · Browser ลองซ้ำได้แค่ `retry_assertions_for` = 1 วินาที (นับจากครั้งแรกที่ไม่ผ่าน) แต่งานใช้ 2.5 วินาที |
| B รอปุ่ม enable แล้วตรวจทันที / อ่านค่าแล้วเทียบเอง | FAIL | FAIL `!= Hello World!...` | รอผิดสิ่ง (ปุ่ม Start enable อยู่แล้ว) · `Get Text` ที่ไม่มี operator ไม่ลองซ้ำเลย |
| C รอผลลัพธ์ / รอ state แล้วค่อย assert | PASS | PASS | รอสัญญาณที่พิสูจน์ผล |
| D implicit wait 5 วินาที / `Set Retry Assertions For 5s` | FAIL | PASS | implicit wait รอแค่ "หา element เจอ" — `#loaded-text` อยู่ใน DOM ตั้งแต่แรก · Browser ผ่านแต่ทำให้ assertion ที่ผิดจริงทุกตัวช้าลง |
| E คลิกปุ่มที่ยัง disable | FAIL `but it was 'Wait for me'` | **PASS** | Selenium คลิกปุ่ม disable **ไม่ error** และไม่มีอะไรเกิดขึ้น — ความผิดไปโผล่ที่ขั้นถัดไป · Playwright รอให้ element enabled ก่อนคลิก (actionability) |
| F รอ enable แล้วคลิก / timeout 1 วินาที | PASS | FAIL `locator.click: Timeout 1000ms exceeded` | การรอของ action ใช้ timeout ของไลบรารี ต้องยาวกว่า 3 วินาที |

แหล่ง: `retry_assertions_for` = 1 วินาที นับจากครั้งแรกที่ไม่ผ่าน (REF-022, source ของ Browser 21.0.0) · เงื่อนไขก่อนคลิกของ Playwright: visible, stable, receives events, enabled (REF-070) · พฤติกรรมของ Selenium เมื่อคลิกปุ่ม disable มาจากการวัด ไม่ได้อ่านจากเอกสาร

กฎที่ควรได้ (ข้อ 5): (1) `Wait Until Element Is Enabled/Visible` ก่อน **คลิกหรือพิมพ์** ลบได้เมื่อย้ายไป Browser (2) การรอ **ผลลัพธ์ที่ช้ากว่า 1 วินาที** ห้ามลบ — เปลี่ยนเป็น `Wait For Elements State` หรือ `Wait For Response` พร้อม timeout ที่มีชื่อ (3) `${x}= Get Text` แล้วเทียบเองไม่ลองซ้ำ — ใช้ assertion operator · ฉบับแก้รัน 5 รอบติด 4/4 ทุกรอบ · ข้อสังเกต: เดโมต้นฉบับที่ดัดแปลงมาใช้ API 1 วินาที เคส A ของ Browser จึงผ่าน ส่วน ShopLab ใช้ 2.5 วินาที A จึงพัง — ใช้เป็นคำถามได้ว่า "ผ่านเพราะถูก หรือผ่านเพราะเร็วพอ"

**3.6** → `L3_pom/LoginPage.py`, `L3_pom/pom_python_tests.robot`, `L3_pom/pom_layered_tests.robot` (ใช้ `L3_layers/` ของ 3.4 + เพิ่ม `Submit Empty Login Form`, `Field Error Should Be` และ `${LOGIN_FIELD_ERROR}`) · ทั้งสามแบบผ่าน 4/4, รันเฉลย + suite ของ 3.4 สามรอบติดผ่านทุกรอบ · ตารางที่วัดได้:

| วัด | แบน | คลาส Python | แยกชั้น (3.4) |
|---|---|---|---|
| `data-testid="login-button"` เปลี่ยนชื่อ ต้องแก้ | 4 บรรทัด | 1 บรรทัด | 1 บรรทัด |
| ขั้นตอนย่อยใน log เมื่อ test พัง | เห็นทุกขั้น (ใน test เอง) | **ไม่เห็น** — มีแค่ `Log In As`, `Login Error Should Be` และข้อความของ Selenium | เห็นทุกขั้น ซ้อนตามชั้น |
| screenshot ตอนพัง | ได้ (run_on_failure ปกติของ SeleniumLibrary) | **ไม่ได้** — เรียก method ของ SeleniumLibrary ตรงจาก Python จึงข้าม run_on_failure | ได้ (`Capture Failure Evidence` ใน `core/selenium.resource`) |
| เปลี่ยน locator จาก command line (`--variable LOGIN_BUTTON:...`) | ไม่ได้ | ไม่ได้ (ค่าคงที่ในคลาส) | **ได้** — ทดสอบด้วยค่าที่ผิดแล้ว test แยกชั้นพัง ส่วนแบบ Python ยังผ่าน (ตัวแปรจาก command line ชนะตัวแปรใน resource: REF-021 §2.6.5) |

คำตอบที่ดีของข้อ 4 ไม่ใช่ "แบบไหนดีที่สุด" แต่ระบุเงื่อนไข: แบบ Python เหมาะเมื่อหน้าจอมีตรรกะมาก (คำนวณ, วนตาราง) และทีมถนัด Python — ต้องเติมการจับภาพเองใน `except` · แบบแยกชั้นอ่าน log ง่ายกว่าสำหรับคนที่ไม่ได้เขียน · scope ของคลาส: เฉลยใช้ `GLOBAL` เพราะไม่มี state — ถ้าผู้เรียนเก็บค่า (เช่น ชื่อผู้ใช้ล่าสุด) ไว้ใน `self` ต้องเป็น `TEST`

**3.7** → `L3_xpath/xpath_locators.resource` + `L3_xpath/xpath_tests_fixed.robot` (สำเนาของ test ใน starter ที่ import locator ของเฉลย — **แก้ test ที่ใดต้องแก้อีกไฟล์ให้ตรงกัน**) · การ์ด `/lab` หัวข้อ 16 อยู่ใน `practice-app/public/js/lab-traps.js` — ความไม่สะดวกทุกจุดตั้งใจ อย่า "แก้" · ผล starter (2026-12-13): 8 test พังทั้ง 8 ด้วยสาเหตุไม่ซ้ำกัน · เฉลยผ่าน 8/8:

| test | locator ของ starter | ผลที่วัดได้ | กลุ่ม | ทางแก้ในเฉลย |
|---|---|---|---|---|
| Amount | `contains(@class,'ll-item')][.//span[contains(.,'Amount')]]//input` | **5** ตัว — กล่องแม่ `ll-items` ก็ตรง แล้ว `//input` ใต้กล่องแม่คือทุกช่อง | หลายตัว | class แบบคำเต็มด้วย `concat(' ', normalize-space(@class), ' ')` + label เทียบตรงตัว |
| Account no. | `css:#ll-3f9a2c` (ก๊อปจาก DevTools) | **0** — id สุ่มใหม่ทุก render | 0 ตัว | หาจาก label |
| Tab | `normalize-space(text())='Loan details'` | **0** — text node ลูกตรงคือ `" details"` | 0 ตัว | `normalize-space(.)` |
| Submenu | `//li[ll-sub][.//span='Customer search']/div` | **2** — `<li>` แม่ก็มี span นั้นในลูกหลาน ตัวแรกคือ title "Customers" คลิกแล้วเมนูแม่พับ | หลายตัว | เล็งที่ `div.ll-sub-title` เอง (หรือ `./div`) |
| Details | `//tr[td[contains(.,'{account}')]]//button` | **3** (`-1`, `-10`, `-11`) — ตัวแรกบังเอิญถูกเพราะแถว `-1` อยู่บนสุด: ถ้าไม่นับ test นี้ **ผ่าน** | หลายตัว (ผ่านเพราะโชค) | `td[1][normalize-space(.)=...]` |
| Status | `td[count(//th[contains(.,'Status')]/preceding-sibling::th)+1]` | **1** ตัวแต่ผิด: ได้ `2026-09-30` แทน `Active` — union ของพี่น้องก่อนหน้าของ 2 หัวคอลัมน์ = 3 → `td[4]` | 1 ตัวแต่ผิด | หัวคอลัมน์เทียบตรงตัว |
| Read-only | `//div[ll-readonly]//span[2]` | **2** (Branch และ Note) | หลายตัว | label → `following-sibling::span[1]` |
| Dialog | locator เดียวกับช่องบนหน้า | ปิด dialog = 1 · **เปิด = 2** (ช่องของ dialog ถูกสร้างตอนเปิด) | ขึ้นกับสภาพหน้าจอ | scope ด้วย `//div[@class='ll-main']` กับ `//div[@role='dialog']` |

ข้อ 5 (ลืม `\[`) วัดบน RF 7.5.1: ตอน import Robot พิมพ์ `[ ERROR ] ... Setting variable '${AMOUNT_INPUT}' failed: String '${ITEM}' used with invalid index ... it needs to be escaped like '\[...'` แต่ข้อความใน test คือ `Variable '${AMOUNT_INPUT}' not found.` — สอนว่า **อ่าน ERROR ด้านบนของ console ก่อนข้อความของ test** · ต่อยอด (2): `Ann Lee` มี 2 แถว (`100-200-1` Active, `100-200-11` Dormant) ต้องเพิ่มเงื่อนไขอีกคอลัมน์ เช่น Status · โครง oracle: test ไม่ได้เชื่อ locator ที่ทดสอบ แต่อ่าน label ของกล่องที่ element นั้นอยู่ด้วย JavaScript (`Label Of Form Item Should Be`) — ถ้าผู้เรียนถามว่าทำไมไม่ใช้ locator ตรวจ locator ให้ชี้ว่านั่นคือการให้ตัวทำตรวจตัวเอง

**3.8** → `L3_layers/locators/history_locators.resource` · `pages/history_keywords.resource` · `tests/L3_04_loanlab_history.robot` · ใบรับที่กรอกแล้ว `L3_layers/intake/payment-history.md` · ผ่าน 4/4 (2026-12-13)
- starter ที่ยังไม่มี locator/page: `Resource file '..\pages\history_keywords.resource' does not exist.` แล้วทุก test พัง — ตั้งใจ
- **การรอหลังเปลี่ยน filter** คือหัวใจของข้อนี้: หน้าไม่มีสัญญาณระหว่างโหลด เฉลยรอ "ผลที่คาด" ด้วย `Wait Until Keyword Succeeds ${DEFAULT_TIMEOUT} 0.2s` · วัดแล้ว: เครื่อง local ไม่ใส่การรอก็ผ่าน 2/2 รอบ (API ตอบเร็ว) แต่ตั้ง `latencyMs` 600 แล้ว test template พัง (`Several failures occurred`) ส่วนเฉลยผ่าน 4/4 — ใช้ข้อนี้สอนว่า "ผ่านบนเครื่องเรา" ไม่ได้พิสูจน์การรอ
- test ที่ไม่ต้องรอ: test แรกเพราะ Test Setup เลือก All ทับ All (ไม่เกิด `change`) · test ว่างเพราะ `History Should Be Empty` รอ element ที่มองเห็นอยู่แล้ว
- แถวที่ 5 `All / POSTED` → `REVERSAL    PAYMENT` (รายการกลับเป็น POSTED และการจ่าย 2,500 ยัง POSTED เรียงใหม่ไปเก่า) — วัดแล้วผ่าน
- ผู้เรียนที่แตะ `core/` (เช่น เพิ่ม timeout ใหม่ หรือ keyword "Select Filter" กลาง) ให้ถามว่าหน้าจออื่นใช้ด้วยหรือไม่ ถ้าไม่ใช้ ให้ย้ายกลับไป `pages/` · ผู้เรียนที่ใช้ `Sleep` หลัง filter = ไม่ผ่าน
- รัน `tools/check_keyword_calls.py solutions/workbook` แล้วเจอจริงตอนทำเฉลย: `pages/history_keywords.resource` เรียก `Lists Should Be Equal` โดยไม่ import Collections — รันผ่านเพราะไฟล์ test import Collections มาทางอ้อม (ผ่าน resource ของ API) แก้แล้วด้วย `Library Collections` ในไฟล์ page · ใช้สอนว่า resource ต้อง import สิ่งที่ตัวเองใช้ ไม่พึ่งผู้เรียก
- ใบรับหัวข้อ 6 ที่ดี: ขอ `aria-busy` บนตารางระหว่างโหลด + ทางเลี่ยงคือรอผลที่คาด · หัวข้อ 2 ต้องบอกว่าเลขสินเชื่อ/เลขอ้างอิงอ่านจาก response ของ API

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

**5.5** → `L5_05_syntax_traps_fixed.robot` · starter พัง 6/6 (2026-12-13, RF 7.5.1 + SeleniumLibrary 6.9.0) · เฉลยผ่าน 6/6:

| test | ข้อความที่วัดได้ | ต้นเหตุ | ทางแก้ |
|---|---|---|---|
| 1 JS `//` | `Evaluating expression 'None >= 17' failed: TypeError` | บรรทัด `...` ถูกต่อเป็นโค้ดบรรทัดเดียว `//` จึงกิน `return` ไปด้วย → keyword คืน `None` เงียบ ๆ | ลบ comment `//` อธิบายใน `#` ของ Robot แทน |
| 2 หัวข้อหน้า | `Evaluating expression "Elements Lab == 'Elements Lab'" failed: SyntaxError` | `${heading}` ถูกวางเป็นข้อความดิบ | `$heading == $TITLE` |
| 3 รหัส `007` | `SyntaxError: leading zeros in decimal integer literals are not permitted` | `007` กลายเป็นตัวเลขของ Python | `$line_code == '007'` |
| 4 `and` | `No keyword with name 'and' found.` | ไม่มี `AND` ตัวใหญ่ → ทุกช่องคือชื่อ keyword ที่ไม่มี argument | `AND` |
| 5 argument บังตัวแปร | `Element 'id:loaded-text' not visible after 1 second.` | `${timeout}` กับ `${TIMEOUT}` คือตัวเดียวกันภายใน keyword (Robot ไม่สนตัวพิมพ์/ช่องว่าง/`_`) | ตั้งชื่อ argument ให้ต่างจริง (`${button_timeout}`) |
| 6 dict ใน IF | `NameError: name 'Active' is not defined` + คำแนะนำ `Try using "$account == 'Active'"` | `${account}[status]` ถูกวางเป็นข้อความดิบ — **คำแนะนำของ Robot ผิด** (เทียบทั้ง dict กับข้อความ) | `$account['status'] == 'Active'` |

`robot --dryrun` จับได้ 1 ใน 6 ข้อ (test 4 `and`) อีก 5 ข้อผ่าน dryrun เพราะพังตอนประเมินค่าขณะรัน (วัด 2026-12-13) — ใช้ต่อกับบทเรียน 5.4 · ข้อ 4 ของโจทย์: `VAR ${c} 10` แล้ว `IF ${c} == '10'` → `10 == '10'` เป็น False **ไม่มี error** เข้า ELSE (วัดแล้ว) · ข้อที่ field manual ยกมาแต่ **ไม่เกิดบน RF 7.5.1** จึงไม่ใส่ในแบบฝึก: `IF ${element}` กับ WebElement ผ่านได้ และ `[Arguments] ${report}=${REPORT}` ได้ค่าของตัวแปร suite ถูกต้อง · ข้อ `$var` ใน list comprehension กับ Python < 3.12 ทดลองไม่ได้ (เครื่องมี 3.13) จึงไม่ใส่

**5.6** → `L5_06_field_traps_fixed.robot` · การ์ด `/lab` หัวข้อ 17 ใน `practice-app/public/js/lab-traps.js` · เฉลยผ่าน 5/5 สามรอบติด สองชุด (ก่อนและหลังปรับ dialog) · ผล starter ที่วัดได้ (2026-12-13) เป็นชั้น ๆ:

| test | starter | แก้ mask อย่างเดียว | แก้ mask + ปิด dialog | กับดักของ test นั้นเอง |
|---|---|---|---|---|
| 1 เกณฑ์ของตัวเอง | พัง: 0 แทน 3 (mask) | พัง: 0 แทน 1 | พัง: 0 แทน 1 | ฟอร์มค้าง `C003` → ค้น `C003 + O-1001` → `E-NODATA` |
| 2 อ่านหลังโหลดเสร็จ | พัง: 0 แทน 2 | **ผ่าน** | ผ่าน | mask โผล่หลังคลิก ~80 ms — `Wait Until Element Is Not Visible` ผ่านทันทีก่อนเริ่มโหลด |
| 3 session หมดอายุ | พัง: `ElementClickInterceptedException` ที่ checkbox | พังแบบเดิม | พัง: `Expected error ... did not occur` | ไม่มี allowlist → `E-SESSION` ถูกบันทึกว่า "ไม่มีข้อมูล" |
| 4 ค้นต่อหลัง dialog | พัง: intercepted ที่ปุ่ม Search | พังแบบเดิม | **ผ่าน** | ปิด dialog ด้วย `text()='Ok'` (ปุ่มเขียน `OK`) ใน `Run Keyword And Ignore Error` → dialog ค้างบังทุกอย่างถัดไป (โดมิโน: test 3 พังเพราะ dialog ของบรรทัดแรกใน test เดียวกัน) |
| 5 เมนูยาว | พัง: `Group "Reports" did not expand after 3 clicks` | พังแบบเดิม | พังแบบเดิม | ตัวตรวจบังคับให้รายการอยู่ในกรอบเมนู ทั้งที่ Click Element เลื่อนหาเอง → คลิกซ้ำ = กาง/พับ/กาง แล้ว fail |

ภาพหลักฐาน: ถ้าแก้ลำดับไม่ครบ (ปิด dialog ก่อนแคป) ภาพเหลือแค่ตารางว่าง (วัดแล้ว — กล่อง dialog หายทันทีที่กด OK) · เฉลยใช้ `Capture Element Screenshot` ของกล่อง dialog ก่อนปิด ได้ `evidence/dialog-C009-E-NODATA.png` และ `dialog-C001-E-SESSION.png` · ข้อ 3 ของโจทย์: ราย 3–50 = 48 ราย ถูกบันทึกว่า "ไม่มีข้อมูล" พร้อมภาพ และ suite PASS ทั้ง 50 · **สิ่งที่ค้นพบตอนทำเฉลย:** รุ่นแรกออกแบบให้ backdrop ที่กำลัง fade บังการคลิก แต่ Chrome 158 + chromedriver ปล่อยให้ WebDriver คลิกทะลุ backdrop ที่ fade อยู่ได้ (วัด 3 รอบ test ผ่าน) ทั้งที่ `elementFromPoint` ใน DevTools คืนกล่อง dialog — ส่วน dialog ที่ **เปิดอยู่เต็ม** บังทุกครั้ง จึงเปลี่ยนกับดักเป็น "dialog ไม่ถูกปิด" · `Close Error Dialog` ยังรอให้ backdrop หายเพราะใช้เวลาไม่เกิน 0.6 วินาที แต่ไม่ได้อ้างว่าเป็นทางแก้

## ระดับ 6

**6.1** → `libraries/LoanLabRules.py` + `L6_01_python_library.robot` · Robot แปลง `"300"` เป็น `Decimal` และ `"2026-01-09"` เป็น `date` จาก type hint · ทุกค่าขอบตรงกับ API

**6.2** → `listeners/ResultSummary.py` · ข้อผิดพลาดสองข้อที่ผมเจอเองตอนทำเฉลย (ใช้สอนได้): (1) อ่าน `${OUTPUT DIR}` ใน `close()` → "RobotNotRunningError: Cannot access execution context" ต้องอ่านตอนเริ่ม suite (2) พิมพ์สัญลักษณ์ ✗ บน console Windows (cp1252) → `UnicodeEncodeError` ใน listener

**6.3** → `args/smoke.args`, `args/nightly.args`, `modifiers/SelectRequirements.py` · option ที่วางหลัง `-A` ถูกอ่านเป็น path เพราะไฟล์ argument จบด้วย path ของข้อมูล (ทดลองแล้ว: "File or directory to execute does not exist") → วาง option ก่อน `-A` · modifier กับ `REQ-NOPE-99` หยุดการรันด้วย "No test covers requirement(s): REQ-NOPE-99"

**6.4** ทดลองแล้วบน RF 7.5.1: `--output results/x/output.json` เขียน JSON · `--rerunfailed output.json` รับ JSON ได้ · `rebot --merge` รวม JSON สองไฟล์ได้ · Libdoc สร้าง HTML ของทั้ง library และ resource

**6.5** → `tools/run_with_rc.py` · ทดลองแล้ว: ปกติ rc 0 → exit 0 · `--variable SHIPPING_FEE:99` rc 2 → exit 1 (FAILED) · `--nosuchoption` rc 252 → exit 2 (BROKEN)

**6.6** → `L6_csv_logic/order_cases.py`, `order_cases_library.resource`, `test_order_cases.py`, `parity.robot`, `run_mutations.py` · ผลที่วัดได้ (2026-12-13): unit test 26/26 ใน 0.1 วินาที · parity 14/14 (13 ไฟล์ + 1 test เลือก ID 5 กรณี) · ใส่บั๊ก 8 แบบ จับได้ 8 (unit และ parity จับได้ทั้งคู่ทุกแบบ) ใช้เวลา ~11 วินาที · ตรวจว่าสคริปต์รายงานบั๊กที่หลุดได้จริง: `isdigit` → `isdecimal` ไม่มี test ครอบ ผลคือ "1 survived" และ exit 1 · เปลี่ยนบรรทัด `Resource` ของ `order_cases_usage.robot` เป็นของใหม่แล้วผ่าน 3/3 ไม่มี WARN
- จุดที่ผู้เรียนมักพลาด: (1) ข้อความ error ที่ฝัง list — Robot พิมพ์ `${missing}` เป็น `['quantity']` (แบบ repr ของ list) ไม่ใช่ `quantity` (2) ลืม `ROBOT_SUPPRESS_NAME` → ข้อความขึ้นต้นด้วย `DataFileError:` parity จับได้ (3) `Run Keyword And Expect Error` กับข้อความที่มี `['TC-9']` แบบ glob ไม่มีวันตรง เพราะ `[...]` คือกลุ่มตัวอักษร (glob เป็นค่า default, มี `EQUALS:`/`STARTS:` ให้ใช้: REF-134) — starter รุ่นแรกของผมพังเพราะจุดนี้เอง แก้ด้วย `STARTS:` (4) เลือก ID แล้วคืนตามลำดับที่พิมพ์ ไม่ใช่ลำดับในไฟล์
- ต่อยอด (1): parity จะพังทันทีที่แก้เลขบรรทัด — ขั้นตอนที่ปลอดภัยคือ แก้ test ที่ล็อกพฤติกรรมเดิม (`test_line_number_ignores_dropped_blank_rows_known_legacy_quirk`) ให้คาดค่าใหม่ → แก้โค้ด → ตัดแถวนั้นออกจาก parity พร้อมบันทึกว่า "ตั้งใจต่าง" → แจ้งคนที่อ่านข้อความ error · ต่อยอด (2): `'๓'.isdigit()` เป็น True และ `int('๓')` = 3 (ตรวจบน Python 3.13) ของเดิมจึงรับเลขไทย — ไม่มีคำตอบเดียว แต่ต้องมี test ที่ล็อกการตัดสินใจ
- ที่มา: ดัดแปลงจากชุดทดลองของผู้ใช้ (โฟลเดอร์ exercises ที่เจ้าของเนื้อหาอนุญาต 2026-12-02) — เขียนใหม่ทั้งหมดบนข้อมูล ShopLab (คอลัมน์, ข้อความ error, ไฟล์ข้อมูล) ไม่มีชื่อระบบหรือคอลัมน์ของต้นฉบับ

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

**8.8** → `tools/manager_report.py` + `tools/test_manager_report.py` (12 test ผ่าน) · ผลกับ nightly จริง (2026-12-13, 139/139 ผ่าน):
- สถานะ `NOT READY` — `LL-EOD-04 (Settlement on T+1) is not covered` · อัตราผ่าน 100.0% (139 of 139) · ความครอบคลุม 83.3% ของ 12 ข้อ (ขาด LL-EOD-04 High และ LL-EOD-06 Medium) · flaky "not measured" · nightly 106.0 วินาที
- นี่คือคำตอบของเกณฑ์ "100% แต่ไม่พร้อม": ตัวหารมาจาก `scope.csv` ไม่ใช่จาก test ที่มี · ผู้เรียนที่คำนวณความครอบคลุมจาก tag ที่เจอใน output จะได้ 100% เสมอ = ไม่ผ่าน
- กฎสถานะในเฉลย (นโยบายตัวอย่าง): High ที่ไม่ใช่ `passing` → NOT READY · fail อื่น หรือกักกันเกิน 14 วัน/ไม่มีวันที่ → READY WITH RISKS · ไม่มี scope → UNKNOWN (exit code 2)
- 3.8 ติด tag `LL-RPT-01/02/04` ให้ test ของหน้า Payment History เพื่อให้รายงานนับได้ — ชี้ให้ผู้เรียนเห็นว่าความครอบคลุมขึ้นกับ **tag requirement ที่ติดไว้ตั้งแต่ตอนเขียน test**
- สคริปต์อ้าง `classify` จาก `flake_rate.py` (8.5) เพื่อให้นิยาม FLAKY มีที่เดียว

---

## Assignments — หมายเหตุการให้คะแนน

- **A1** บั๊ก API ในขอบเขต: BUG-03 (search ตัวพิมพ์), BUG-04 (sort ราคาแบบข้อความ), BUG-05 (pagination), BUG-10 (จำนวนเกิน 10), BUG-13 (ข้อความ login บอกว่ามีผู้ใช้) — ทุกตัวจับได้จาก API ตาม [bug-catalogue.md](bug-catalogue.md)
- **A2** BUG-01 ต้องเห็นจากหน้าตะกร้า (สรุปค่าส่ง) · BUG-11 ใช้บัญชี `locked` ที่ seed ไว้ · BUG-13 ดูข้อความบนหน้า login
- **A3** ชุดอ้างอิงจับได้ 10/10 · ส่วนฐานข้อมูลให้คะแนนจากการรันปกติ (grader ใช้ data folder ชั่วคราว)
- **A4–A5** ไม่มี grader — ใช้เกณฑ์ในเอกสาร assignment และให้ผู้เรียนสาธิต
- **Capstone** เกณฑ์ ≥ 10/13 เท่ากับ capstone LoanLab ของคอร์ส · ยังไม่มีชุดอ้างอิง Robot แบบ SeleniumLibrary ที่วัดกับ `--bugs loanlab` ครบ 13 ตัว (ชุด Robot เดิม `tests/robot/tests/loanlab/` ใช้ Browser library)

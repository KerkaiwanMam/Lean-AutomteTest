# Robot Framework Workbook — แบบฝึกจาก 0 ถึงระดับโปร

> ใช้คู่กับ **คู่มือช่าง Robot Framework** (`robot-framework-handbook.html`, 22 บท) และโมดูล M11–M12 ของคอร์ส · 9 ระดับ (0–8) · 41 แบบฝึก · ⏱ รวมประมาณ 56 ชม. · งานที่ให้คะแนน (assignments) อยู่ใน [assignments.md](assignments.md)

## วิธีใช้เอกสารนี้

1. **อ่านบทใน handbook ก่อน** แล้วทำแบบฝึกของบทนั้น — ทุกแบบฝึกบอกเลขบทไว้ในบรรทัด "อ่านก่อน"
2. ทำตาม **ลำดับระดับ** ระดับหลังใช้ทักษะของระดับก่อนเสมอ
3. แบบฝึกเสร็จเมื่อผ่าน **เกณฑ์ผ่าน** ทุกข้อ ไม่ใช่เมื่อ test เขียว — เกณฑ์หลายข้อตรวจสิ่งที่ test เขียวแล้วก็ยังผิดได้ (เช่น รหัสผ่านหลุดใน log, test พึ่งลำดับการรัน)
4. เปิด `<details>` คำใบ้เมื่อติดเกิน 20 นาทีเท่านั้น เฉลยเต็มอยู่ที่ผู้สอน

**ระบบที่ใช้ฝึก:** ShopLab และ LoanLab ใน `practice-app/` เท่านั้น — แบบฝึกชุดนี้ **ไม่ใช้โค้ด ข้อมูล หรือหน้าจอจากโปรเจกต์ที่ handbook ยกเป็นตัวอย่าง** handbook ใช้อ่านหลักการ ส่วนการลงมือทำทั้งหมดอยู่บนระบบฝึกของคอร์ส

**เครื่องมือ:** handbook ใช้ **SeleniumLibrary** แบบฝึกระดับ 3 และ 5 จึงใช้ SeleniumLibrary ตาม ส่วนโมดูล M11–M12 ของคอร์สสอน **Browser library** — หลักการเรื่อง locator การรอ และการแยกชั้นใช้ได้กับทั้งสองตัว ต่างกันที่ชื่อ keyword

---

## ทักษะที่ตลาดต้องการ และแบบฝึกที่ฝึกทักษะนั้น

หลักฐานเรื่องตลาดงานสำหรับ Robot Framework ในไทยมีน้อย ตารางนี้จึงแยกระดับของหลักฐานไว้ชัดเจน

| ทักษะ | หลักฐานที่อ่านได้จริง (พ.ย. 2026) | ฝึกที่ |
|---|---|---|
| Robot Framework + Python | ประกาศ 2 ฉบับที่เปิดอ่านได้ระบุทั้งคู่ (Bangkok Bank: Robot Framework ในรายการเครื่องมือ · Yael Acceptic: Python + Robot Framework) — ทั้งสองประกาศปิดรับแล้ว (REF-130, REF-131) | ทุกระดับ · Python library ระดับ 6 |
| ทดสอบ UI ด้วย Selenium | Bangkok Bank ระบุ Selenium (REF-130) | ระดับ 3, 5 |
| ทดสอบ REST API | Yael Acceptic ระบุการทดสอบ REST API (REF-131) · ประกาศในไทย 2 ฉบับตามรายงานใน repo ระบุ API testing (REF-132 — ยังไม่ได้เปิดประกาศเอง) | ระดับ 1, 2, 4 |
| ฐานข้อมูล / SQL | Yael Acceptic ระบุ PostgreSQL และ MongoDB (REF-131) · Manatal ระบุ SQL เป็นข้อพึงประสงค์ (REF-132 ผ่านรายงานใน repo — ยังไม่ได้เปิดประกาศเอง) | ระดับ 4 |
| CI/CD และ Git | Yael Acceptic ระบุ CI/CD (REF-131) · Manatal ระบุ CI/CD และ Git (REF-132 ตามรายงานใน repo) | ระดับ 6, 7, 8 (รันขนาน) |
| ออกแบบ framework / test architecture | Yael Acceptic ระบุ test architecture และ framework design (REF-131) | ระดับ 3, 6, 7 |
| รายงานผลอัตโนมัติ | Yael Acceptic ระบุการสร้างและดูแล automated test reports (REF-131) | ระดับ 5, 6 |
| Mobile (Appium) | Bangkok Bank ระบุ Appium, iOS, Android (REF-130) | **ไม่อยู่ในแบบฝึกชุดนี้** — practice app เป็นเว็บ |

ผลค้นหาประกาศอีกราว 20 ฉบับ (ส่วนใหญ่ต่างประเทศ) พูดถึง SeleniumLibrary, RequestsLibrary, DatabaseLibrary, SSHLibrary และ Jenkins ด้วย แต่ผมอ่านได้เพียงบทสรุปของผลค้นหา ยังไม่ได้เปิดประกาศจริง จึงไม่นับเป็นหลักฐานในตาราง

---

## แผนที่: บทของ handbook ↔ แบบฝึก

| บท handbook | หัวข้อ | แบบฝึก | Assignment |
|---|---|---|---|
| 01–02 | Robot คืออะไร · ติดตั้ง รัน อ่านผล | 0.1–0.3 | – |
| 03 | ไวยากรณ์ | 1.1 | A1 |
| 04 | ตัวแปร | 1.2, 1.3 | A1 |
| 05 | Keyword ของตัวเอง | 1.4 | A1 |
| 06 | Control flow | 2.1, 2.2 | A1 |
| 07 | Setup, Teardown, Tag | 2.3, 2.4 | A1 |
| 08 | สถาปัตยกรรมแยกชั้น | 3.4 | A2, Capstone |
| 09 | Locator | 3.1 | A2 |
| 10 | Data-driven | 4.1 | A3 |
| 11 | การรอ | 3.2, 3.3 | A2 |
| 12 | ทำให้ test ไม่ flaky | 5.1, 5.2 | A4 |
| 13 | ข้อความ error และหลักฐาน | 3.3, 5.3 | A4 |
| 14 | ตรวจก่อน commit และ debug | 5.4 | A5 |
| 15 | Anti-pattern และ checklist | 7.4 | A5 |
| 16 | Suite, library, resource, variable file | 1.2, 3.4 | A2 |
| 17 | Timeout, ชื่อ keyword ชนกัน, สถานะ, การหยุดรัน | 2.4, 2.5, 6.5 | A1, A5 |
| 18 | การรันและจัดการผลลัพธ์ขั้นสูง | 6.3, 6.4 | A5 |
| 19 | Python library และ listener | 6.1, 6.2 | A5 |
| 20 | เครื่องมือเสริม (Libdoc ฯลฯ) | 6.4 | A5 |
| UG2 | User Guide ภาค 2 | ทบทวนผ่านทุกระดับ | – |
| 21 | Robocop, pre-commit, RobotCode | 7.1, 7.2 | A5 |
| 22 | Jenkins | 7.3 (ส่วนต่อยอด) | A5 |
| – (เพิ่มจากตลาด) | API testing, database testing, วัดผลด้วย grader | 4.2, 4.3, 4.4 | A3, Capstone |
| – (M12 §5, M17, M16, M05) | รันขนานด้วย pabot · วัดอัตรา flaky · ด่านกันยิงระบบจริง · ตัดสินว่าจะ automate อะไร | 8.1–8.7 | A5 (ส่วน CI), Capstone |

---

## เตรียมเครื่อง (ทำครั้งเดียว)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install robotframework-datadriver
npm ci --prefix practice-app
npm start --prefix practice-app
```

ทุกคำสั่งในเอกสารนี้รันจากโฟลเดอร์ `tests/robot` ใน venv เดียวกัน และต้องเปิด ShopLab ไว้ที่ `http://localhost:3000` ก่อน · ไฟล์เริ่มต้น (starter) อยู่ที่ `tests/robot/exercises/` · งานของคุณให้เก็บใน `tests/robot/my-work/` (สร้างเอง) เพื่อไม่ปนกับ suite อ้างอิงของคอร์ส

**กติกาทุกแบบฝึก**
- ไม่มีรหัสผ่านจริงในไฟล์ `.robot` — ใช้ environment variable
- ไม่ใช้บัญชี `customer` ที่ seed ไว้ใน test ที่ใส่รหัสผิด: ใส่ผิด 5 ครั้งติดกันบัญชีจะถูก lock (REQ-AUTH-05) และ suite อื่นทั้งหมดที่ใช้บัญชีนี้จะพัง ให้สร้าง user ใหม่ด้วย `Create Test User`
- test ทุกตัวต้องรันเดี่ยวได้ (`-t "ชื่อ test"`) และรันสลับลำดับได้ (`--randomize tests`)

---

## ระดับ 0 — เริ่มต้น: ติดตั้ง รัน และอ่านผล (⏱ 2 ชม.)

### 0.1 รันครั้งแรก
- **อ่านก่อน:** handbook บท 01–02 · M11 §2
- **โจทย์:** ติดตั้งตามหัวข้อ "เตรียมเครื่อง" แล้วรัน `robot --outputdir results/first tests/api/products_api.robot`
- **เกณฑ์ผ่าน:** `robot --version` แสดง 7.x · suite ผ่านทั้งหมด · มีไฟล์ `output.xml`, `log.html`, `report.html` ใน `results/first`

### 0.2 อ่านผลลัพธ์ทั้ง 3 ไฟล์
- **อ่านก่อน:** handbook บท 02 ("3 ไฟล์ที่ได้ออกมา") · M11 §8
- **โจทย์:** จากผลของ 0.1 ตอบ 5 คำถาม: (1) มีกี่ test ผ่าน/ไม่ผ่าน (2) test ใดใช้เวลานานที่สุด (3) keyword ใดใน test นั้นกินเวลามากที่สุด (4) request ที่ส่งไปหา `/api/products` ครั้งแรกมี query อะไร (5) ไฟล์ไหนที่ CI ควรเก็บไว้ ถ้าเก็บได้ไฟล์เดียว เพราะอะไร
- **เกณฑ์ผ่าน:** ตอบครบพร้อมบอกว่าดูจากไฟล์ไหน ส่วนไหนของไฟล์

### 0.3 Return code คือภาษาที่ CI ใช้คุยกับ Robot
- **อ่านก่อน:** handbook บท 17 ("Return code")
- **โจทย์:** รัน `solutions/workbook/L1_02_variables.robot` สามแบบ แล้วดู `$LASTEXITCODE` หลังแต่ละครั้ง: (1) ปกติ (2) `--variable SHIPPING_FEE:99` (3) `--nosuchoption`
- **เกณฑ์ผ่าน:** บันทึก return code ทั้ง 3 ครั้ง และอธิบายได้ว่าทำไมแบบที่ 2 ได้เลข 2 แต่แบบที่ 3 ได้ 252
- <details><summary>คำใบ้</summary>return code 1–249 คือ "จำนวน test ที่ไม่ผ่าน" ส่วน 252 คือ "ข้อมูลหรือ option ผิด" (User Guide 7.5.1 §3.1.3)</details>

**เช็กลิสต์ระดับ 0:** ☐ ติดตั้งและรันได้ ☐ หาสาเหตุ fail จาก log.html ได้ ☐ อ่าน return code ได้

---

## ระดับ 1 — ไวยากรณ์ ตัวแปร และ keyword (⏱ 5 ชม.)

### 1.1 แก้ไฟล์ที่ไวยากรณ์พัง
- **อ่านก่อน:** handbook บท 03
- **ไฟล์เริ่มต้น:** `exercises/L1_broken_syntax.robot` (มีจุดผิด 5 จุด)
- **โจทย์:** รัน `robot --dryrun exercises/L1_broken_syntax.robot` อ่านข้อความ error ทีละข้อ แก้จนผ่าน **โดยไม่เปลี่ยนสิ่งที่ test ตรวจ**
- **เกณฑ์ผ่าน:** `--dryrun` ผ่านและไม่มี WARN · รันจริงผ่าน 3 test · เขียนสั้นๆ ว่าจุดผิดแต่ละจุดเกิดจากกฎข้อไหนของบท 03

### 1.2 ตัวแปร 4 เครื่องหมาย 4 ระดับ
- **อ่านก่อน:** handbook บท 04 และ 16 (variable file) · M11 §4
- **โจทย์:** เขียน suite `my-work/L1_variables.robot` ที่พิสูจน์ด้วย test (ไม่ใช่ด้วย `Log`) ว่า:
  1. `${}` `@{}` `&{}` `%{}` ต่างกันอย่างไร รวมถึง `%{NAME=ค่าเริ่มต้น}`
  2. ตัวแปรที่สร้างด้วย `VAR ... scope=SUITE` ใน test หนึ่ง ใช้ได้ใน test ถัดไป แต่ตัวแปรใน keyword ไม่รั่วออกมา
  3. `--variable` จากบรรทัดคำสั่งชนะค่าใน `*** Variables ***`
- **เกณฑ์ผ่าน:** suite ผ่าน · รันซ้ำด้วย `--variable` แล้ว test ข้อ 3 ไม่ผ่านด้วยข้อความที่อ่านแล้วรู้ว่าค่าไหนชนะ · ไม่ใช้ `Set Suite Variable` (ใช้ `VAR` แบบ RF 7)

### 1.3 Secret: รหัสผ่านต้องไม่หลุดเข้า log
- **อ่านก่อน:** handbook บท 04 ("Secret")
- **โจทย์:**
  1. เขียน test login ผ่าน API ด้วย RequestsLibrary โดยรับรหัสผ่านจาก `%{SHOPLAB_PASS}` เป็นชนิด `Secret`
  2. รัน แล้วค้นรหัสผ่านใน `output.xml` และ `log.html` — **จะเจอ** ให้หาว่าหลุดจาก keyword ไหน เพราะอะไร
  3. แก้จนค้นไม่เจอ โดย test ยังผ่าน
  4. เพิ่ม test รหัสผิดที่ใช้ user ใหม่ (ห้ามใช้ `customer`)
- **เกณฑ์ผ่าน:** ค้นรหัสผ่านใน output ทั้ง 3 ไฟล์ได้ 0 ครั้ง · ไม่ตั้ง `SHOPLAB_PASS` แล้ว suite fail พร้อมข้อความบอกวิธีแก้ ไม่ใช่ skip
- <details><summary>คำใบ้</summary>Secret ซ่อนค่าตอนส่งระหว่าง keyword แต่ตอนที่คุณเรียก <code>.value</code> แล้วส่งให้ library ที่ log request body ค่านั้นก็หลุด ลองดูว่า <code>Set Log Level</code> คืนค่าอะไร</details>

### 1.4 เขียน keyword ของตัวเอง
- **อ่านก่อน:** handbook บท 05
- **โจทย์:** สร้าง `my-work/resources/quote.resource` ที่มี keyword:
  1. `Fresh Customer With Cart` — argument `${sku}` และ `${qty}=1` (ค่าเริ่มต้น) คืน session alias
  2. `Get Quote` — ใช้ named argument `coupon=` ได้
  3. `Quote Should Follow Pricing Rules` — ตรวจทุก field ของ quote ตาม REQ-PRC-01..06 และข้อความ fail บอกเหตุผล (เช่น "shipping 50 แต่ควรเป็น 0 เพราะ subtotal 1000")
  4. keyword แบบ embedded argument: `Cart With "${sku}" Should Have Shipping ${expected}`
  แล้วเขียน test ค่าขอบของค่าส่งฟรีด้วยราคาที่ seed ไว้: BOOK-002 (999), ELEC-003 (1000), BOOK-001 (1001)
- **เกณฑ์ผ่าน:** ทุก keyword มี `[Documentation]` ที่ตอบว่า **ทำไม** ต้องมี ไม่ใช่แค่ทำอะไร · เปิด Bug Mode (`BUG-01`) แล้ว test ที่ราคา 1000 ต้องไม่ผ่าน

**เช็กลิสต์ระดับ 1:** ☐ อ่าน error ของ `--dryrun` แล้วแก้ได้ ☐ เลือกเครื่องหมายตัวแปรและ scope ถูก ☐ ซ่อนค่าลับได้จริง ☐ ออกแบบ keyword ที่อ่านแล้วรู้เรื่อง

---

## ระดับ 2 — Control flow, setup/teardown, tag และสถานะ (⏱ 5 ชม.)

### 2.1 IF และ FOR สามแบบที่ใช้จริง
- **อ่านก่อน:** handbook บท 06
- **โจทย์:** ด้วย API ของ ShopLab เขียน test ที่ใช้ (1) `FOR ... IN` วนทุกหมวดจาก `GET /api/categories` แล้วตรวจว่าจำนวนตรงกับ `GET /api/products?category=...` (2) `CONTINUE` ข้ามสินค้าที่ stock เป็น 0 และ `BREAK` เมื่อเจอตัวแรกที่มีของ (3) `FOR ... IN RANGE` เดินทุกหน้าของ pagination แล้วตรวจว่าไม่มีสินค้าซ้ำ (4) `IF / ELSE IF / ELSE` ใน keyword ที่คืนค่า
- **เกณฑ์ผ่าน:** ข้อความ fail ใน loop บอกว่า **รอบไหน** ผิด (เช่นชื่อหมวด) · เปิด Bug Mode แล้ว test pagination ต้องไม่ผ่าน (BUG-05)

### 2.2 WHILE ต้องมีเพดาน · TRY ต้องจับเฉพาะสิ่งที่คาด
- **อ่านก่อน:** handbook บท 06 (WHILE + เพดานเวลา, TRY/EXCEPT/FINALLY)
- **โจทย์:** `GET /api/lab/flaky` ตั้งใจให้ล้มสลับกับผ่าน
  1. เขียน `WHILE` ที่เรียกจนได้ 200 โดยมี `limit=` และ `on_limit_message=` ที่บอกว่าควรไปดูอะไร
  2. เขียน `TRY / EXCEPT` ที่จับ **เฉพาะ** HTTP 500 (`type=glob`) แล้วตรวจข้อความ error
  3. เขียน `TRY / FINALLY` ที่ล้างตะกร้าเสมอแม้ส่วนกลางจะพัง
- **เกณฑ์ผ่าน:** ไม่มี loop ใดไม่มีเพดาน · ถ้าเปลี่ยน `EXCEPT` ให้จับทุกอย่าง ต้องอธิบายได้ว่าเสียอะไรไป

### 2.3 ลำดับจริงของ setup และ teardown
- **อ่านก่อน:** handbook บท 07 (หัวข้อลำดับการทำงานจริง และหัวข้อที่ว่า teardown มีไว้เก็บกวาด ไม่ใช่ตรวจผล)
- **โจทย์:** เขียน suite ที่มี Suite Setup/Teardown, Test Setup/Teardown และ keyword ที่มี `[Teardown]` ทุกตัว `Log` คำว่า `ORDER n:` · ให้ keyword หนึ่ง fail ระหว่างทาง แล้วพิสูจน์ด้วย test ว่า teardown ของมันยังทำงาน
- **เกณฑ์ผ่าน:** ลำดับใน log.html ตรงกับที่คุณทำนายไว้ก่อนรัน · ไม่มี assertion ทางธุรกิจอยู่ใน teardown

### 2.4 Tag เลือกว่าจะรันอะไร · SKIP คือสถานะที่สาม
- **อ่านก่อน:** handbook บท 07 (Tag, SKIP) และ 17 ("สถานะของเคส")
- **โจทย์:** ติด tag `smoke`, `REQ-xxx`, `slow`, `known-issue` ให้ test ใน suite ของคุณ แล้วรันคำสั่งต่อไปนี้ จดจำนวน test และ return code:
  `--include smoke` · `--include "api AND REQ-AUTH-03"` (มีช่องว่างรอบ `AND` — แบบติดกัน RF 7.5.1 เตือนว่าความหมายจะเปลี่ยนใน RF 8) · `--exclude slow` · `--skip known-issue` · `--variable TARGET_ENV:production` (คู่กับ `Skip If` ใน test ที่ใช้ได้เฉพาะนอก production)
- **เกณฑ์ผ่าน:** ตารางผลครบ 5 คำสั่ง · อธิบายได้ว่า `--skip` ต่างจาก `--exclude` ตรงไหนในรายงาน · test รหัสผิดใช้ user ใหม่

### 2.5 Timeout และ keyword ชื่อชนกัน
- **อ่านก่อน:** handbook บท 17
- **โจทย์:**
  1. keyword ที่เรียก `/api/lab/delay?ms=3000` โดยมี `[Timeout] 1s` — test ต้องพิสูจน์ว่า timeout ทำงาน
  2. ลองดักด้วย `Run Keyword And Expect Error` ก่อน แล้วด้วย `TRY / EXCEPT` — จดว่าแบบไหนดักได้
  3. resource 2 ไฟล์ที่มี keyword ชื่อเดียวกัน: แสดงข้อความ error เมื่อเรียกแบบกำกวม และเรียกให้ถูกด้วยชื่อเต็ม `ชื่อไฟล์.ชื่อ keyword`
- **เกณฑ์ผ่าน:** suite ผ่านทั้ง `robot` และ `robot --dryrun` (ดูคำใบ้)
- <details><summary>คำใบ้</summary>ใน RF 7.5.1 <code>Run Keyword And Expect Error</code> ไม่ดัก timeout แต่ <code>TRY/EXCEPT</code> ดัก timeout ของ keyword ข้างในได้ · <code>--dryrun</code> ตรวจชื่อ keyword แม้อยู่ใน <code>Run Keyword And Expect Error</code> — ดู tag <code>robot:no-dry-run</code> ใน User Guide §3.5.6</details>

**เช็กลิสต์ระดับ 2:** ☐ loop ทุกตัวมีเพดาน ☐ teardown ใช้เก็บกวาดเท่านั้น ☐ เลือก test ด้วย tag pattern ได้ ☐ แยก FAIL / SKIP / PASS และ return code ได้

---

## ระดับ 3 — UI ด้วย SeleniumLibrary: locator, การรอ, สถาปัตยกรรม (⏱ 8 ชม.)

### 3.1 Locator ที่ไม่พังเมื่อ UI ขยับ
- **อ่านก่อน:** handbook บท 09 · M07
- **โจทย์:**
  1. หน้า `/lab` หัวข้อ 3 "Dynamic IDs & classes" — id และ class เปลี่ยนทุกครั้งที่โหลดหน้า: หาปุ่ม "Save changes" และช่อง Nickname ให้คลิก/กรอกได้ก่อนและหลัง `Reload Page`
  2. ค้นหา "Testing" ในหน้าแรก แล้วพิสูจน์ด้วยตัวเลขว่า `contains(text(), "Testing")` เจอ 3 ตัว แต่ `normalize-space()="Agile Testing"` เจอ 1 ตัว
  3. สร้าง locator ของ "การ์ดสินค้า" จากชื่อที่ผู้ใช้เห็น (placeholder `{name}`) แทนการเก็บ locator ทีละสินค้า
- **เกณฑ์ผ่าน:** ไม่มี XPath ที่อิงตำแหน่ง (`div[3]`) หรือ id/class ที่สุ่ม · locator ทุกตัวอยู่ในไฟล์ `*_locators.resource` พร้อม comment ว่าเลือกเพราะอะไร
- **ต่อยอด:** สินค้า `27" 4K Monitor` มี `"` อยู่ในชื่อ ทำให้ locator ที่ครอบด้วย `"..."` พัง — แก้ด้วย XPath `concat()`

### 3.2 รอสัญญาณ ไม่ใช่รอเวลา
- **อ่านก่อน:** handbook บท 11
- **โจทย์:** หน้า `/lab` หัวข้อ 2 "Dynamic loading" และ 14: (1) กด Start แล้วรอข้อความ "Hello World! Content loaded." (2) ปุ่มที่ enable หลัง 3 วินาที (3) element ที่โผล่หลัง 2.5 วินาที (4) progress จน "Complete!" (5) toast ที่หายใน 2 วินาที
- **เกณฑ์ผ่าน:** ไม่มี `Sleep` ในไฟล์ test และไฟล์หน้าจอ · ค่า timeout ทุกตัวเป็นตัวแปรที่มีชื่อและ comment บอกเหตุผล · implicit wait = 0 · รันติดกัน 5 รอบผ่านทุกรอบ

### 3.3 "นิ่งแล้ว" ไม่ใช่ "มีแล้ว" · "มองเห็น" ไม่ใช่ "อยู่ใน DOM"
- **อ่านก่อน:** handbook บท 11 ("รอจนกว่าจะนิ่ง") และ 13 ("มองเห็น" กับ "เรนเดอร์อยู่" ในบท 09)
- **โจทย์:**
  1. เขียน `Wait Until Count Is Stable    ${locator}` ด้วย `WHILE ... limit=` ที่คืนจำนวนเมื่อจำนวนไม่เปลี่ยนสองรอบติด และเมื่อไม่นิ่ง fail พร้อมจำนวนที่เห็นทุกรอบ
  2. เขียน `Element Should Be Rendered    ${locator}    ${what}` ที่แยกสองกรณีในข้อความ fail: ไม่มีใน DOM เลย (locator ผิด) กับ มีใน DOM แต่มองไม่เห็น (หน้าจออยู่ผิดสถานะ)
- **เกณฑ์ผ่าน:** มี test ที่พิสูจน์ข้อความ fail ของกรณี "0 matches" ด้วย `Run Keyword And Expect Error`

### 3.4 แยกชั้น และห้ามเรียกย้อน
- **อ่านก่อน:** handbook บท 08 และ 16 · M12 §1 · M15 §2
- **ไฟล์เริ่มต้น:** `exercises/L3_flat_ui.robot` — ผ่านเกือบทุกครั้ง แต่ผิดทุกกฎของบท 08, 09, 11
- **โจทย์:** refactor เป็นโครงสร้าง `locators/ → core/ → pages/ → flows/ → tests/` โดย test ทั้ง 3 ยังพิสูจน์สิ่งเดิม
  - `core/core.resource` เป็นไฟล์รวม import ที่ **ไม่มี keyword ของตัวเอง**
  - SeleniumLibrary ถูก import ที่เดียว
  - test ที่ไม่ได้ทดสอบหน้า login ให้ login ผ่าน API แล้วฝัง cookie `sl_token`
- **เกณฑ์ผ่าน:** ไฟล์ test ไม่มี locator ไม่มี URL ไม่มี `Sleep` · ไม่มีชั้นล่างที่ import ชั้นบน · ไม่มี WARN "imported with different arguments" · เพิ่มหน้าจอใหม่ 1 หน้าได้โดยแตะไม่เกิน 3 ไฟล์ (อธิบายในรายงาน)

**เช็กลิสต์ระดับ 3:** ☐ locator อิงสิ่งที่ผู้ใช้เห็นหรือ attribute ที่ตั้งไว้เพื่อ test ☐ ไม่มี Sleep ที่ไม่มีเหตุผล ☐ แยกชั้นได้และอธิบายกฎได้ ☐ ข้อความ fail แยก "locator ผิด" กับ "หน้าจอผิด" ได้

---

## ระดับ 4 — Data-driven, API และฐานข้อมูล (⏱ 8 ชม.)

### 4.1 Decision table จาก CSV
- **อ่านก่อน:** handbook บท 10 · M12 §3 · [REQUIREMENTS-LOANLAB.md](../../../practice-app/REQUIREMENTS-LOANLAB.md) §3
- **โจทย์:** ทำ decision table ของการชำระหนี้ LoanLab (R1–R6) เป็น CSV อย่างน้อย 9 แถว รวมค่าขอบ 499.99 / 500.00 / 9,999.99 / 10,000.00 / 10,000.01 และยอดคงเหลือ 300 แล้วขับด้วย DataDriver
  1. **ตรวจไฟล์ให้จบใน Suite Setup** ด้วย keyword Python ที่อ่าน CSV เป็น dict (`csv.DictReader`) และรายงาน **ทุก** ปัญหาพร้อมเลขบรรทัด
  2. แถวที่ไม่ใช่ของรอบนี้ (คอลัมน์ `run_on`) ให้ **SKIP พร้อมเหตุผล** ไม่ใช่ PASS เงียบๆ
  3. เลือกแถวจากบรรทัดคำสั่งได้ (เช่น เฉพาะ R4)
  4. แถวที่ถูกปฏิเสธต้องตรวจว่ายอดคงเหลือไม่เปลี่ยน (LL-PAY-10)
- **เกณฑ์ผ่าน:** ใส่แถวที่ผิด 2 จุดใน CSV แล้ว Suite Setup รายงานครบทั้ง 2 จุดในการรันครั้งเดียว · อธิบายได้ว่าทำไม `--include R4` ใช้กับ DataDriver ตรงๆ ไม่ได้
- <details><summary>คำใบ้</summary>Robot กรอง tag ก่อนที่ DataDriver จะสร้าง test ดู option <code>include=</code> ของ DataDriver · ใน RF 7.5.1 tag pattern แบบ <code>R4ORR5</code> มี WARN ว่าความหมายจะเปลี่ยนใน RF 8 ให้เขียนแบบมีช่องว่าง</details>

### 4.2 API test ของ LoanLab
- **อ่านก่อน:** M13 · REQUIREMENTS-LOANLAB.md §4, §6
- **โจทย์:** ใช้ keyword ใน `resources/api/loanlab_api.resource` เขียน test:
  1. ลูกค้าอีกคนอ่าน Loan และประวัติของเราไม่ได้ (404) — ต้องใช้ user สองคนในหนึ่ง test
  2. ลูกค้า reverse รายการไม่ได้ (403) และยอดไม่เปลี่ยน
  3. reverse บางส่วนแล้วสถานะเป็น `PARTIALLY_REVERSED` ยอดคืนถูก
  4. `reference` เดิมใช้ซ้ำแล้วได้ 409 `DUPLICATE_REVERSAL` และไม่มีอะไรเปลี่ยน
  5. response ของการชำระมีทุก field ตามสัญญา และเลขรายการตรงรูปแบบ `PM-YYYYMMDD-NNNNNN`
- **เกณฑ์ผ่าน:** ทุก test สร้างลูกค้าและ Loan ของตัวเอง · ข้อ 5 อ่านชื่อ field จาก response จริง (มีสอง field ที่ชื่อคล้ายกัน — อันไหนคือเลขรายการ?)

### 4.3 พิสูจน์ผลที่ฐานข้อมูล
- **อ่านก่อน:** M14 · M01b §4
- **โจทย์:** ด้วย DatabaseLibrary (SQLite `practice-app/data/shoplab.db`) เขียน test ที่ (1) ชำระผ่าน API แล้วมีแถวใน `ll_transactions` หนึ่งแถว จำนวนเงินเป็นสตางค์ถูก (2) การชำระที่ถูกปฏิเสธไม่ทิ้งแถว (3) ledger = outstanding หลังชำระและ reverse (4) reversal ทุกรายการชี้ไปยัง PAYMENT ที่มีจริง
- **เกณฑ์ผ่าน:** เชื่อมต่อแบบ **read-only** และพิสูจน์ได้ว่าการ UPDATE ถูกปฏิเสธ · ไม่มี WARN ของ keyword ที่ deprecated

### 4.4 วัดว่า suite ของคุณจับบั๊กได้จริงกี่ตัว
- **อ่านก่อน:** [docs/assessments/README.md](../../assessments/README.md) (หัวข้อ grader)
- **โจทย์:** รัน grader ของคอร์สกับ suite 4.1 + 4.2 ของคุณ:
  ```powershell
  python tools/grade_suite.py --cwd tests/robot --cmd "..\..\.venv\Scripts\robot --outputdir {out} my-work/L4_01.robot my-work/L4_02.robot" --bugs LL-BUG-01,LL-BUG-02,LL-BUG-03,LL-BUG-04,LL-BUG-05,LL-BUG-06,LL-BUG-07,LL-BUG-08,LL-BUG-09,LL-BUG-13
  ```
- **เกณฑ์ผ่าน:** baseline เขียว · จับได้อย่างน้อย 8 จาก 10 · บั๊กที่จับไม่ได้ เขียนว่าต้องเพิ่ม test แบบไหน

**เช็กลิสต์ระดับ 4:** ☐ แยกข้อมูลออกจากขั้นตอนและตรวจข้อมูลก่อนรัน ☐ ทดสอบสิทธิ์ด้วยผู้ใช้สองคน ☐ ตรวจฐานข้อมูลแบบ read-only ☐ วัดคุณภาพ suite ด้วยบั๊กที่ฝังไว้

---

## ระดับ 5 — ความเสถียร หลักฐาน และ debug (⏱ 6 ชม.)

### 5.1 แก้ suite ที่ flaky
- **อ่านก่อน:** handbook บท 12
- **ไฟล์เริ่มต้น:** `exercises/L5_flaky.robot` — 5 test แต่ละตัวผ่านบ้างไม่ผ่านบ้าง หรือไม่ผ่านด้วยเหตุผลที่ไม่เกี่ยวกับ ShopLab
- **โจทย์:** หา **สาเหตุ** ของแต่ละ test (ไม่ใช่แค่ทำให้ผ่าน) เขียนตาราง สาเหตุ → วิธีแก้ แล้วแก้
- **เกณฑ์ผ่าน:** `robot --randomize tests` ผ่าน 5 รอบติด · test ทุกตัวผ่านเมื่อรันเดี่ยวด้วย `-t` · ไม่มี retry ที่ทำ **action ที่มีผลข้างเคียง** ซ้ำ · ทุก timeout มีชื่อและเหตุผล

### 5.2 เลือกเครื่องมือลองซ้ำให้ถูกงาน
- **อ่านก่อน:** handbook บท 12 ("เลือกเครื่องมือลองซ้ำให้ถูกงาน", "เช็คก่อนทำ")
- **โจทย์:** สำหรับ 5 สถานการณ์ เลือกระหว่าง keyword รอของ library / `Wait Until Keyword Succeeds` / `WHILE ... limit=` / `FOR` ที่เปลี่ยนวิธีแต่ละรอบ พร้อมเหตุผล: (1) ปุ่มที่ enable หลังโหลด (2) ตารางที่ค่อยๆ ได้ค่าครบ (3) API ที่ล้มสลับ (4) การกดชำระเงิน (5) เมนูที่บางครั้งคลิกปกติไม่ติด · แล้วเขียน `Ensure Cart Contains    ${sku}` แบบ check-before-act ที่เรียกซ้ำกี่ครั้งก็ไม่เพิ่มของซ้ำ
- **เกณฑ์ผ่าน:** ข้อ (4) ต้องอธิบายได้ว่าทำไม **ห้าม** retry · keyword เรียก 2 ครั้งติดแล้วตะกร้ามีของชิ้นเดียว

### 5.3 หลักฐานและข้อความ fail ที่คนตี 2 แก้เองได้
- **อ่านก่อน:** handbook บท 13
- **โจทย์:**
  1. test แบบ template ค้นหา 3 คำ (เจอหลายตัว / เจอตัวเดียว / ไม่เจอเลย) เก็บภาพหลักฐานแยกโฟลเดอร์ต่อเคส **รวมกรณีไม่เจอ**
  2. แยกภาพ debug (ตอน fail) ออกจากภาพหลักฐาน
  3. เขียนข้อความ fail ใหม่ 4 ข้อจากของเดิมที่บอกแค่ว่า "พัง" ให้มีครบ 3 ส่วน: อะไรพัง · หลักฐาน · ไปเช็กอะไรต่อ
- **เกณฑ์ผ่าน:** โฟลเดอร์ `evidence/<ชื่อ test>/` มีภาพครบทุกเคส · เพื่อนอ่านข้อความ fail แล้วบอกได้ว่าจะแก้ไฟล์ไหนโดยไม่ต้องรันซ้ำ

### 5.4 รูรั่วของ --dryrun
- **อ่านก่อน:** handbook บท 14
- **ไฟล์เริ่มต้น:** `exercises/L5_dryrun_hole.robot` — `--dryrun` ผ่าน แต่มีชื่อ keyword ผิด 2 จุด
- **โจทย์:** (1) หาทั้ง 2 จุดโดยไม่เปิด browser และไม่เรียก API (2) อุดจุดที่ชื่อ keyword อยู่ในตัวแปรด้วย `Keyword Should Exist` ใน Suite Setup (3) เขียนสคริปต์ Python ด้วย `robot.api.parsing` ที่อ่านทุกไฟล์ `.robot`/`.resource` แล้วรายงานการเรียก keyword ที่ไม่มีอยู่จริง **รวมใน TRY/EXCEPT** โดยคืน exit code 1 เมื่อเจอ
- **เกณฑ์ผ่าน:** สคริปต์เจอจุดใน EXCEPT ของไฟล์เริ่มต้น และรายงาน 0 จุดกับ suite ที่ถูกต้องของคุณ (ไม่มี false positive)

**เช็กลิสต์ระดับ 5:** ☐ หาสาเหตุ flaky ได้ ไม่ใช่แค่เพิ่ม retry ☐ เลือกเครื่องมือลองซ้ำถูก ☐ เก็บหลักฐานที่ส่งคนอื่นได้ ☐ ตรวจโค้ดก่อน commit โดยไม่ต้องเปิด browser

---

## ระดับ 6 — ระดับโปร: Python library, listener และ run management (⏱ 8 ชม.)

### 6.1 Python library เป็น oracle อิสระ
- **อ่านก่อน:** handbook บท 19 · M12 §2
- **โจทย์:** เขียน library แบบ class (`@library(scope="GLOBAL", auto_keywords=False)`) ที่มี keyword `Expected Minimum Payment`, `Expected Payment Decision` (ตามลำดับการตรวจ LL-PAY-11) และ `Next Business Day` — ใช้ type hint `Decimal` และ `date` ให้ Robot แปลงค่าให้ แล้วเขียน test ที่เทียบผลของ API กับ oracle ทุกค่าขอบ
- **เกณฑ์ผ่าน:** oracle คำนวณจากข้อความ requirement ไม่ได้ลอกโค้ดของแอป · ศุกร์ → จันทร์ และ เสาร์/อาทิตย์ → จันทร์ ถูก · error ของ library เป็น `AssertionError` ที่อ่านรู้เรื่อง

### 6.2 Listener ที่คนนอกทีมอ่านผลได้
- **อ่านก่อน:** handbook บท 19 ("Listener")
- **โจทย์:** listener API v3 ที่เขียน `summary.csv` (suite, test, status, เวลา, tag, tag ที่เป็น requirement, ข้อความ) ลงโฟลเดอร์ output และพิมพ์ test ที่ fail บน console ทันทีที่เกิด รับชื่อไฟล์เป็น argument ได้
- **เกณฑ์ผ่าน:** ใช้ได้กับ suite ใดก็ได้ด้วย `--listener` · ทำงานบน Windows console ที่ใช้ cp1252 โดยไม่ error · ไม่มี error "Calling method ... of listener failed" ใน console
- <details><summary>คำใบ้</summary>ตอน <code>close()</code> อ่าน <code>${OUTPUT DIR}</code> ด้วย BuiltIn ไม่ได้แล้ว (RF 7.5.1: "Cannot access execution context") — เก็บค่าไว้ตอนเริ่ม suite แรก</details>

### 6.3 Argument file และ pre-run modifier
- **อ่านก่อน:** handbook บท 18
- **โจทย์:** (1) argument file `smoke.args` (เร็ว, API อย่างเดียว) และ `nightly.args` (ทุก suite, รวมแถว `full`, `--loglevel DEBUG:INFO`, output แบบ JSON, xunit, listener ของ 6.2) (2) pre-run modifier ที่รับรายชื่อ requirement เช่น `REQ-PRC-03:REQ-AUTH-03` แล้วเหลือเฉพาะ test ที่ครอบคลุม และ **error ทันที** ถ้า requirement ใดไม่มี test เลย
- **เกณฑ์ผ่าน:** ทั้งสองโปรไฟล์รันผ่าน · อธิบายได้ว่าทำไม option ที่วาง **หลัง** `-A ไฟล์` ถูกอ่านเป็น path ของข้อมูล · modifier กับ requirement ที่ไม่มีอยู่ทำให้การรันหยุดพร้อมข้อความ

### 6.4 รันซ้ำเฉพาะที่พัง รวมผล และทำเอกสาร
- **อ่านก่อน:** handbook บท 18 และ 20
- **โจทย์:** (1) รันให้มี test พัง → แก้ → `--rerunfailed` → `rebot --merge` ได้รายงานเดียว (2) ทำแบบเดียวกันโดยใช้ output แบบ JSON (3) สร้างเอกสาร HTML ของ library 6.1 และ resource หน้าจอหนึ่งไฟล์ด้วย Libdoc
- **เกณฑ์ผ่าน:** รายงานที่ merge แสดงสถานะล่าสุดของ test ที่รันซ้ำ · เอกสาร Libdoc เปิดได้และมี `[Documentation]` ของทุก keyword

### 6.5 แยก "test ไม่ผ่าน" ออกจาก "รันไม่ได้"
- **อ่านก่อน:** handbook บท 17 ("Return code") และ 22 ("exit code")
- **โจทย์:** สคริปต์ห่อคำสั่ง robot ที่แปล return code เป็น 3 ผล: PASSED (0), FAILED (1, มี test ไม่ผ่าน), BROKEN (2, เช่น 252 option ผิด, 253 ถูกหยุด, 255 error ภายใน)
- **เกณฑ์ผ่าน:** ทดสอบได้ครบทั้ง 3 ผลด้วยคำสั่งจริง (เช่น `--variable SHIPPING_FEE:99` และ `--nosuchoption`) · อ้างตาราง return code ของ User Guide §3.1.3

**เช็กลิสต์ระดับ 6:** ☐ เขียน library ที่มี type hint และ error ดี ☐ เขียน listener ที่ใช้ได้จริง ☐ จัดโปรไฟล์การรันด้วย argument file ☐ เลือก test ตาม requirement ☐ แยก FAILED กับ BROKEN ใน CI

---

## ระดับ 7 — ทำงานเป็นทีม: review, lint, pre-commit และ CI (⏱ 6 ชม.)

### 7.1 Robocop และ quality gate แบบ "ห้ามแย่ลง"
- **อ่านก่อน:** handbook บท 21
- **โจทย์:** ติดตั้ง `robotframework-robocop` แล้ว (1) รัน `robocop check` กับงานของคุณ จดจำนวนปัญหาตามระดับ (2) เขียนไฟล์ config ของทีมที่บอกเหตุผลของทุก rule ที่ปิด (3) ตั้ง quality gate: จำนวนปัญหาห้ามมากกว่ารอบก่อน (4) ลอง `robocop format --diff` แล้วตัดสินว่าจะ format ทั้ง repo ทีเดียวหรือไม่ เพราะอะไร
- **เกณฑ์ผ่าน:** config ทุกบรรทัดที่ ignore rule มี comment เหตุผล · มี baseline ที่ commit ได้
- หมายเหตุ: ไฟล์ตัวอย่างของผู้สอนยังไม่ได้รันกับ Robocop จริงในเครื่องของคอร์ส ให้ยึดผลที่คุณรันได้

### 7.2 Pre-commit hook
- **อ่านก่อน:** handbook บท 14 และ 21
- **โจทย์:** สคริปต์ hook ที่รัน (1) `robot --dryrun` (2) สคริปต์ตรวจชื่อ keyword ของ 5.4 (3) `robocop check` ถ้าติดตั้งไว้ — ทั้งหมดไม่ต้องเปิด browser หรือแอป
- **เกณฑ์ผ่าน:** hook ล้มกับ `exercises/L5_dryrun_hole.robot` และผ่านกับงานที่ถูกต้อง · ใช้เวลาไม่เกิน 1 นาที

### 7.3 CI job
- **อ่านก่อน:** handbook บท 22 · M18
- **โจทย์:** เขียน job ของ GitHub Actions ที่ (1) รัน gate ของ 7.2 (2) รัน `nightly.args` ผ่านสคริปต์ 6.5 (3) อ่านรหัสผ่านจาก secret ของ CI (4) อัปโหลดผลแม้ test ไม่ผ่าน · **ต่อยอด:** เขียน pipeline เดียวกันเป็น Jenkinsfile ที่ map ผล FAILED → UNSTABLE และ BROKEN → FAILURE
- **เกณฑ์ผ่าน:** reviewer ชี้ได้ว่ารหัสผ่านมาจากไหนและไม่อยู่ใน YAML · ผลการรันถูกเก็บแม้ job แดง

### 7.4 Code review ตาม anti-pattern checklist
- **อ่านก่อน:** handbook บท 15
- **ไฟล์เริ่มต้น:** `exercises/L7_review_me.robot` (ห้ามรัน ให้ review)
- **โจทย์:** เขียน review comment อย่างน้อย 10 ข้อ: บรรทัด · ปัญหา · ทำไมเป็นปัญหา · ควรเขียนอย่างไร
- **เกณฑ์ผ่าน:** ครอบคลุมทั้งเรื่อง locator, การรอ, ข้อมูลฮาร์ดโค้ด, การกลืน error, ข้อความ fail, ชื่อ test และความปลอดภัย · comment เขียนถึงโค้ด ไม่ใช่ถึงคน

### 7.5 หารหัสผ่านที่หลุดใน log ทั้ง suite
- **อ่านก่อน:** handbook บท 04 (Secret) และ 15 (ความปลอดภัย)
- **โจทย์:** รัน suite ทั้งหมดของคุณแล้วค้นรหัสผ่านฝึกใน output — ใน resource กลาง `Login Via API` สร้าง body ด้วย `Create Dictionary` และส่งด้วย `POST On Session` ส่วน `Create Test User` ได้ response ที่มีรหัสผ่านกลับมา ทั้งสอง library keyword log ค่าเหล่านี้ (ตรวจแล้วบน RequestsLibrary 0.9.7: ใน suite ของ 1.4 เจอ 15 ครั้งจาก `POST On Session` และ 5 ครั้งจาก `Create Dictionary`) ให้เขียน **สำเนา** ของ keyword สองตัวนี้ใน `my-work/` ที่ไม่ทำให้หลุด แล้วพิสูจน์ด้วยการค้น
- **เกณฑ์ผ่าน:** ค้นได้ 0 ครั้งเมื่อใช้ keyword ของคุณ · อธิบายได้ว่าทำไมไม่ควรแก้ resource กลางโดยไม่บอกทีม

**เช็กลิสต์ระดับ 7:** ☐ ตั้งกติกาทีมเป็นไฟล์ ☐ มีด่านก่อน commit ☐ ต่อ suite เข้า CI โดยไม่มีความลับใน repo ☐ review โค้ดของคนอื่นตาม checklist ได้

---

## ระดับ 8 — รันขนาน วัดความเสถียร และตัดสินใจระดับทีม (⏱ 8 ชม.)

ระดับนี้ไม่มีบทใน handbook ให้อ่านก่อน ให้ใช้ M12 §5, M17, M16, M05 และเอกสารของ pabot (README บน GitHub และหน้า PabotLib) แทน · ไฟล์เริ่มต้นอยู่ที่ `exercises/L8_parallel/` และ `exercises/L8_automate/` · **activate venv ก่อนรัน pabot เสมอ** เพราะ pabot เรียก `robot` จาก PATH (M06)

**กติกาเพิ่มของระดับนี้**
- ไฟล์สถานะที่ test เขียน (counter, log การใช้บัญชี) อยู่ใน `results/l8-state/` ลบโฟลเดอร์นี้ก่อนรันทุกครั้ง ไม่อย่างนั้นตัวเลขจะสะสมจากรอบก่อน
- **ทำนายผลก่อนรัน** แล้วจดคู่กับผลจริง แบบฝึกระดับนี้วัดว่าคุณเข้าใจกลไก ไม่ใช่แค่ว่าพิมพ์คำสั่งถูก

### 8.1 แบ่งงานแบบ suite หรือแบบ test
- **อ่านก่อน:** M12 §5 · pabot README (option `--processes`, `--testlevelsplit`)
- **ไฟล์เริ่มต้น:** `exercises/L8_parallel/split/` — suite สั้น 4 ไฟล์ (ไฟล์ละ 1 test 2 วินาที) และ `long_suite.robot` (4 test × 2 วินาที)
- **โจทย์:** ทำนายเวลาก่อน แล้วรันจริง 5 แบบ: (1) `robot` (2) `pabot --processes 2` (3) `pabot --processes 4` (4) `pabot --processes 4 --testlevelsplit` (5) `pabot --processes all --testlevelsplit` · ใช้บรรทัด `Elapsed time` ที่ pabot พิมพ์
- **เกณฑ์ผ่าน:** ตาราง ทำนาย / วัดได้ ครบ 5 แบบ · อธิบายได้ว่าทำไมแบบ (3) ไม่เร็วกว่าแบบ (2) เท่าที่คิด (suite ไหนเป็นคอขวด) และส่วนต่างจากเวลาในอุดมคติมาจากอะไร · ตอบได้ว่าเมื่อไร `--testlevelsplit` **ไม่ควร** ใช้ (เช่น suite setup ที่หนัก — โยงไป 8.4)

### 8.2 ไฟล์เดียวกัน หลาย process: race condition และ lock
- **อ่านก่อน:** หน้า PabotLib (`Acquire Lock`, `Release Lock`)
- **ไฟล์เริ่มต้น:** `exercises/L8_parallel/shared/` — 3 suite × 5 test ทุกตัวบวก 1 ลงไฟล์เดียว ค่าที่ถูกคือ 15
- **โจทย์:**
  1. รันด้วย `robot` แล้วด้วย `pabot --processes 3 --testlevelsplit` อ่าน `results/l8-state/counter.txt` ทั้งสองครั้ง รัน pabot ซ้ำ 3 รอบ จดค่าที่ได้
  2. อธิบายด้วยลำดับเหตุการณ์ว่าเลขหายไปได้อย่างไร (อ่าน → รอ → เขียน)
  3. แก้ให้ได้ 15 ทุกรอบ **โดยไม่ทำให้ suite รันทีละตัว** และไม่เปลี่ยนสิ่งที่แต่ละ test ทำ
  4. ทดลอง: ถ้า test ถือ lock แล้ว fail ก่อน `Release Lock` จะเกิดอะไรกับ process อื่น
- **เกณฑ์ผ่าน:** ได้ 15 ติดกัน 3 รอบด้วย pabot · `Release Lock` อยู่ใน `FINALLY` · lock ครอบเฉพาะช่วงอ่าน-เขียน (เวลารวมยังน้อยกว่าการรันด้วย robot) · ข้อ 4 ตอบจากผลที่วัดเอง เพราะเอกสาร PabotLib ไม่ได้บอกว่า lock ที่ไม่ปล่อยจะเป็นอย่างไร
- <details><summary>คำใบ้</summary>ข้อ 4 ลองสอง suite: suite แรกมี test ที่จับ lock แล้ว fail ตามด้วย test ที่ <code>Sleep 6s</code> ส่วน suite ที่สองรอ lock เดียวกัน วัดว่าต้องรอนานเท่าไร แล้วเทียบกับแบบ <code>--testlevelsplit</code></details>

### 8.3 แจกบัญชีทดสอบด้วย value set
- **อ่านก่อน:** หน้า PabotLib (`Acquire Value Set`, `Get Value From Set`, `Release Value Set`) · pabot README (`--resourcefile`)
- **ไฟล์เริ่มต้น:** `exercises/L8_parallel/accounts/` — ทุก test ใช้บัญชี `tester_01` และเขียนเวลาเริ่ม-จบการใช้ลง `results/l8-state/accounts_log.csv`
- **โจทย์:**
  1. รันด้วย `pabot --processes 3 --testlevelsplit` แล้วเขียนสคริปต์ Python ที่อ่าน log และรายงานคู่ที่ใช้บัญชีเดียวกัน **ในเวลาที่ทับกัน** (exit code 1 เมื่อเจอ)
  2. สร้างไฟล์ value set ที่มี 2 บัญชี แล้วแก้ suite ให้ยืมบัญชีจากไฟล์ ใช้ แล้วคืน
  3. รันด้วย 3 process ทั้งที่มีแค่ 2 บัญชี — test ที่สามทำอะไรระหว่างรอ
- **เกณฑ์ผ่าน:** สคริปต์ข้อ 1 เจอการทับกันกับ starter และเจอ 0 กับงานที่แก้แล้ว 3 รอบติด · ไฟล์ value set ไม่มีรหัสผ่าน (เก็บแค่ username แล้วไปหารหัสจาก secret ของ CI) · `Release Value Set` อยู่ใน `FINALLY`
- **ต่อยอด:** ทรัพยากรที่ต้องแยก "ต่อ process" ไม่ใช่ "ต่อ test" (เช่น พอร์ต debug ของ Chrome หรือโฟลเดอร์ profile) ใช้ `${PABOTEXECUTIONPOOLID}` คำนวณได้โดยไม่ต้องมี lock — พิสูจน์ด้วยสคริปต์ข้อ 1 ว่าไม่มีพอร์ตไหนถูกใช้ทับกัน

### 8.4 Setup ครั้งเดียว และ suite ที่ต้องรอกัน
- **อ่านก่อน:** หน้า PabotLib (`Run Setup Only Once`, `Run Teardown Only Once`, `Set Parallel Value For Key`) · pabot README (`--ordering`, `#WAIT`) · M12 §5 (ปัญหา `__init__.robot` ที่ reset DB)
- **ไฟล์เริ่มต้น:** `exercises/L8_parallel/once/` และ `exercises/L8_parallel/order/`
- **โจทย์:**
  1. `once/` — suite setup แทนการ "seed ข้อมูลอ้างอิง" ที่ต้องทำครั้งเดียวต่อรอบ รันด้วย `pabot --processes 4 --testlevelsplit` แล้วนับบรรทัดใน `results/l8-state/setup_log.txt` จากนั้นแก้ให้เหลือ 1 บรรทัด และ teardown ทำครั้งเดียวหลัง process สุดท้าย
  2. `order/` — `robot` ผ่าน แต่ `pabot --processes 2` ไม่ผ่าน หา **สองสาเหตุ** (ค่าข้าม process ไม่ได้ · ลำดับไม่รับประกัน) แล้วแก้ทั้งสองอย่าง
  3. เขียนสั้น ๆ ว่าทำไมทางที่ดีกว่าคือทำให้ suite ไม่ต้องพึ่งกันเลย และเมื่อไรจึงยอมใช้ `--ordering`
- **เกณฑ์ผ่าน:** setup 1 บรรทัด teardown 1 บรรทัด ทั้งตอนรันด้วย pabot และ robot · `order/` ผ่าน 3 รอบติด · ไม่ใช้ `Set Global Variable` ส่งค่าข้าม suite · reader ที่ไม่ได้ค่ามา fail ด้วยข้อความที่บอกวิธีแก้ ไม่ใช่ `'' != ORD-0001`
- <details><summary>คำใบ้</summary>ชื่อ suite ในไฟล์ ordering ต้องตรงกับที่ pabot พิมพ์ตอนรัน ไฟล์ <code>01_writer.robot</code> ได้ชื่อ <code>01 Writer</code> (Robot ตัดเลขนำหน้าเฉพาะเมื่อใช้ <code>__</code> สองตัว) · ถ้าส่ง keyword ที่มี argument เป็น path ให้ <code>Run Setup Only Once</code> บน Windows ลองดู error ที่ได้ แล้วห่อเป็น keyword ที่ไม่มี argument</details>

### 8.5 วัด flaky เป็นตัวเลข ไม่ใช่ความรู้สึก
- **อ่านก่อน:** M17 · handbook บท 12 · NIST/SEMATECH e-Handbook §7.2.4.1 (Wilson interval)
- **โจทย์:**
  1. เขียนสคริปต์ Python ที่รัน suite เดิมซ้ำ N รอบ เก็บ `output.xml` แยกรอบ (`--log NONE --report NONE`) และ **ปฏิเสธ** ถ้า `BASE_URL` ไม่ใช่เครื่องฝึก (รันซ้ำ 20 รอบ = ยิงคำขอ 20 เท่า)
  2. เขียนสคริปต์อ่านผลทุกรอบด้วย `robot.api.ExecutionResult` แล้วรายงานต่อ test: จำนวนรอบ, จำนวน fail, อัตรา fail พร้อมช่วงความเชื่อมั่น 95% แบบ Wilson, กลุ่ม (stable-pass / stable-fail / FLAKY / skip) และข้อความ fail ที่พบบ่อยสุด 2 แบบ
  3. วัด `exercises/L5_flaky.robot` (starter) กับเฉลยของ 5.1 อย่างละ 20 รอบด้วย `--randomize tests`
- **เกณฑ์ผ่าน:** แยก test ที่ "พังทุกรอบ" ออกจาก "พังบางรอบ" ได้ · ใช้ประโยคแบบ "พัง 6 ใน 20 รอบ (30%, ช่วง 95% ≈ 15–52%)" ในรายงานถึง dev · อธิบายได้ว่าทำไม 0/20 ไม่ได้แปลว่าอัตราพังเป็น 0 (ขอบบนของช่วงยังไม่ใช่ 0) · สคริปต์ข้อ 2 ไม่พังบน console Windows (cp1252)
- <details><summary>คำใบ้</summary>Wilson: ศูนย์กลาง = (p + z²/2n) ÷ (1 + z²/n) · ครึ่งความกว้าง = z·√(p(1−p)/n + z²/4n²) ÷ (1 + z²/n) โดย z = 1.96 · PowerShell ไม่ขยาย <code>*</code> ให้ ต้องใช้ <code>glob</code> ในสคริปต์เอง</details>

### 8.6 ด่านกันพลาด: หยุดก่อนยิงระบบที่ไม่ใช่ของฝึก
- **อ่านก่อน:** M16 (environments) · handbook บท 15 (ความปลอดภัย)
- **โจทย์:** เขียน keyword `Assert Safe Target    ${url}` ที่ fail ทันทีถ้า host ไม่อยู่ในรายชื่อที่อนุญาต (`localhost`, `127.0.0.1`) แล้วเขียน test พิสูจน์ว่า:
  1. host ของ ShopLab ผ่าน รวมถึงการสะกดแบบตัวใหญ่ (`HTTP://LOCALHOST:3000`)
  2. host อื่นถูกปฏิเสธพร้อมข้อความที่บอกว่าต้องทำอะไร — รวม `staging.shoplab.test` จนกว่าจะมีคนเพิ่มเองโดยรู้ตัว
  3. host หน้าตาคล้าย `http://127.0.0.1.example.net/` และ `http://127.0.0.1@example.net/` ถูกปฏิเสธ
  4. URL ที่ไม่มี scheme ถูกปฏิเสธพร้อมเหตุผล
  5. ด่านทำงาน **ก่อน** ส่งคำขอ (error ต้องเป็นของด่าน ไม่ใช่ connection error) และเทียบกับกรณีไม่มีด่าน
  6. ข้อความยาวของ `Fail` ไม่กลายเป็น tag ของ test
- **เกณฑ์ผ่าน:** เรียกด่านใน Suite Setup แล้วรัน suite ด้วย `--variable BASE_URL:https://shop.example.com` → ทุก test fail โดยไม่มีคำขอใดออกไป · เพิ่ม host ได้จากบรรทัดคำสั่งเท่านั้น ไม่แก้ไฟล์ · ตรวจ host ที่ parse แล้ว ไม่ใช่ค้นข้อความใน URL
- <details><summary>คำใบ้</summary><code>urllib.parse.urlsplit(url).hostname</code> ตัด user-info และพอร์ตออก และแปลงเป็นตัวเล็กให้ · argument ตัวที่สองของ <code>Fail</code> คือ tag — ต่อข้อความด้วย <code>VAR ... separator=</code> ก่อน</details>

### 8.7 อะไรควร automate: ด่านก่อน เงินทีหลัง
- **อ่านก่อน:** M05 (สูตรจุดคุ้มทุน) · M20
- **ไฟล์เริ่มต้น:** `exercises/L8_automate/candidates.csv` — 6 เคสของ ShopLab/LoanLab พร้อมความถี่ เวลาทำมือ เวลาสร้าง เวลาดูแล และคะแนน 1–5 ของ risk, stability, oracle, feasibility (**ตัวเลขเป็นค่าสมมติ**)
- **โจทย์:** เขียนสคริปต์ Python ที่ตัดสินแต่ละแถวตามลำดับนี้ แล้วเขียน unit test ด้วย `unittest`:
  1. **ด่าน** (ไม่ผ่านข้อใดก็ไม่ต้องคิดเงิน): oracle ≤ 2 → ทำมือ · feasibility ≤ 2 → ยังทำไม่ได้ · stability ≤ 2 → รอให้นิ่ง
  2. **จุดคุ้มทุน** (รอบ) = เวลาสร้าง ÷ (เวลาทำมือ − เวลาดูแลต่อรอบ) ตาม M05 แปลงเป็นเดือนด้วยความถี่
  3. **เกณฑ์ของทีม:** risk ≥ 4 ยอมรอคุ้มทุนได้ 12 เดือน นอกนั้น 6 เดือน (เป็นนโยบายตัวอย่าง ไม่ใช่มาตรฐาน)
- **เกณฑ์ผ่าน:** unit test ครอบคลุมด่านทั้ง 3, กรณีค่าดูแล ≥ เวลาทำมือ (ไม่มีวันคุ้ม), เคสที่ไม่เคยรัน, ค่าที่อยู่บนเส้นเกณฑ์พอดี และคะแนนนอกช่วง 1–5 · เขียนย่อหน้าถึงหัวหน้าทีมสำหรับเคสที่ผลออกมา "ทำมือ (ทบทวนภายหลัง)" ว่าต้องเปลี่ยนตัวเลขไหนผลถึงจะพลิก
- **ต่อยอด:** เพิ่มแถวจากงานจริงของคุณ 3 แถวโดยวัดเวลาเอง แล้วดูว่าคะแนนไหนที่คุณเดา

**เช็กลิสต์ระดับ 8:** ☐ เลือกวิธีแบ่งงานของ pabot จากรูปร่างของ suite ☐ ป้องกันทรัพยากรที่ใช้ร่วมด้วย lock / value set / pool id ได้ถูกงาน ☐ ไม่ให้ suite พึ่งกัน หรือถ้าจำเป็นก็บังคับลำดับอย่างตั้งใจ ☐ รายงาน flaky เป็นอัตราพร้อมช่วงความเชื่อมั่น ☐ มีด่านกันยิงระบบที่ไม่ใช่ของฝึก ☐ ตัดสินว่าจะ automate อะไรด้วยตัวเลขที่อธิบายได้

---

## ไฟล์ในแบบฝึกชุดนี้

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| `tests/robot/exercises/L1_broken_syntax.robot` | ไฟล์เริ่มต้นของ 1.1 |
| `tests/robot/exercises/L3_flat_ui.robot` | ไฟล์เริ่มต้นของ 3.4 |
| `tests/robot/exercises/L5_flaky.robot` | ไฟล์เริ่มต้นของ 5.1 |
| `tests/robot/exercises/L5_dryrun_hole.robot` | ไฟล์เริ่มต้นของ 5.4 และ 7.2 |
| `tests/robot/exercises/L7_review_me.robot` | ไฟล์เริ่มต้นของ 7.4 |
| `tests/robot/exercises/L8_parallel/` | ไฟล์เริ่มต้นของ 8.1–8.4 (`split/`, `shared/`, `accounts/`, `once/`, `order/`, `libs/counter.py`) |
| `tests/robot/exercises/L8_automate/candidates.csv` | ไฟล์เริ่มต้นของ 8.7 |
| `tests/robot/solutions/workbook/` | เฉลยของผู้สอน (spoiler) — ดู [docs/instructor/robot-workbook-keys.md](../../instructor/robot-workbook-keys.md) |

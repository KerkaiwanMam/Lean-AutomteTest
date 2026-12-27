# Test Automation the (Very) Hard Way

> คู่มือลงมือทำทีละขั้น: สร้างเฟรมเวิร์กทดสอบอัตโนมัติขึ้นเองตั้งแต่ศูนย์ ด้วย Python standard library ล้วน ๆ — ไม่มี pytest, ไม่มี Playwright, ไม่มี Selenium — แล้วใช้มันจับบั๊กจริงใน ShopLab

**ประเภท:** คอร์สเสริม (supplement) ของ QA Automation Academy · **เวลา:** ~12–15 ชั่วโมง · **ระดับ:** กลาง (หลังจบ M08 Programming for Testers) · **ภาษา:** Python 3.11+

---

## เกี่ยวกับคอร์สนี้

ในคอร์สหลัก ผู้เรียนใช้เครื่องมือสำเร็จรูป: `pytest` รัน test, Playwright รอ element ให้เอง, Robot Framework ทำ report ให้เอง เครื่องมือเหล่านี้ดีมาก — จนวันที่มันพัง แล้วเราไม่รู้ว่าข้างในทำงานอย่างไร

คอร์สนี้กลับด้าน: **เราจะสร้างทุกชิ้นเอง** ทีละชิ้น จากล่างขึ้นบน

1. **เครื่องยนต์ (Engine)** — assertion, exit code, test runner, fixture
2. **ตัวขับ (Drivers)** — HTTP client, database check, WebDriver ที่คุยกับ Chrome ด้วย HTTP + JSON ตรง ๆ
3. **เฟรมเวิร์ก (Framework)** — การรอ (auto-wait), Page Object, รายงาน JUnit XML + screenshot ตอน fail

**ทำไมต้อง "very hard way"?** เพราะเราไม่ได้แค่ "ติดตั้งแล้วไปต่อ" ทุกบทจะ **ตั้งใจให้คุณเจอ error จริง** ก่อน (เช่น `urllib` โยน exception เมื่อเจอ 404, คลิกปุ่มที่ยัง disabled แล้ว "สำเร็จ" ทั้งที่ไม่มีอะไรเกิดขึ้น) แล้วค่อยแก้ — คุณจะเห็นว่าแต่ละชิ้นของ pytest/Playwright มีอยู่เพื่อแก้ปัญหาอะไร

ทุกขั้นมี **check อัตโนมัติ** (`tools/vhw_check.py`) ที่ตรวจงานของคุณกับ ShopLab จริง และหลายขั้นจะ **เปิด Bug Mode ของ ShopLab** เพื่อพิสูจน์ว่า test ของคุณจับบั๊กได้จริง ไม่ใช่แค่ "เขียว"

> 💡 **อยากเห็นปลายทาง?** เฉลยทั้งชุดอยู่ที่ `tests/very-hard-way/solution/` (Spoiler — ผู้สอนใช้ตรวจว่า check ทุกข้อผ่านได้จริง) ลองดูหลังจบแต่ละบทเท่านั้น

## สิ่งที่คุณจะสร้าง

```
vhw-workspace/
├── first_check.py          ← บท 02: test ที่เล็กที่สุดในโลก (exit code)
├── hardway/                ← เฟรมเวิร์กของคุณเอง
│   ├── asserts.py          ← บท 02  expect_equal / expect_true / expect_in
│   ├── runner.py           ← บท 03  ค้นหา test, แยก pass/fail/error, exit code, -k   (บท 10: --junit)
│   ├── fixtures.py         ← บท 04  @fixture, yield teardown, scope="session"
│   ├── api.py              ← บท 05  HttpClient บน urllib + cookie jar
│   ├── db.py               ← บท 06  query() แบบ read-only บน sqlite3
│   ├── webdriver.py        ← บท 07  W3C WebDriver ด้วย HTTP ตรง ๆ   (บท 08: auto-wait)
│   ├── wait.py             ← บท 08  wait_until()
│   └── report.py           ← บท 10  JUnit XML
└── tests/
    ├── fixtures.py         ← base_url, api, customer, browser, driver (+ screenshot ตอน fail)
    ├── pages/              ← บท 09  LoginPage, CatalogPage, LabPage
    ├── test_smoke.py       ← บท 03
    ├── test_api_cart.py    ← บท 05  (จับ BUG-10, BUG-13)
    ├── test_db_stock.py    ← บท 06  (จับ BUG-12)
    ├── test_ui_login.py    ← บท 07  (จับ BUG-13 ผ่านหน้าจอ)
    ├── test_ui_lab.py      ← บท 08
    └── test_ui_search.py   ← บท 09  (จับ BUG-03)
```

```
        ┌──────────── tests/ (test ของคุณ) ────────────┐
        │  test_api_*  test_db_*  test_ui_*  pages/     │
        └───────┬───────────┬──────────┬───────────────┘
   fixtures ──► │           │          │
        ┌───────▼───┐ ┌─────▼────┐ ┌───▼──────────┐        hardway.runner
        │ api.py    │ │ db.py    │ │ webdriver.py │ ◄──── ค้นหา → รัน → นับผล
        │ (urllib)  │ │ (sqlite3)│ │ (urllib+JSON)│        → exit code / JUnit
        └─────┬─────┘ └────┬─────┘ └──────┬───────┘
              │ HTTP       │ อ่านไฟล์     │ HTTP :9515
              ▼            ▼              ▼
        ShopLab /api   shoplab.db    chromedriver ──► Chrome ──► ShopLab หน้าเว็บ
```

## สารบัญ

| โมดูล | บท | สิ่งที่ได้ |
|---|---|---|
| **1 · Introduction** | [00 · Welcome](00-welcome.md) | ภาพรวม เป้าหมาย และวิธีเรียน |
| | [01 · Tips & Tricks](01-tips.md) | เตรียมเครื่อง, workspace, ShopLab, chromedriver, วิธีใช้ check |
| **2 · The Engine** | [02 · Assertions & exit codes](02-assertions.md) | test คือโปรแกรมที่ exit code บอกผล |
| | [03 · The test runner](03-runner.md) | ค้นหา test เอง, แยก fail กับ error, exit code 0/1/5 |
| | [04 · Fixtures](04-fixtures.md) | setup/teardown แบบ `yield`, scope, inject ตามชื่อ parameter |
| **3 · The Drivers** | [05 · HTTP client & API tests](05-http-client.md) | client ที่ไม่ระเบิดเมื่อเจอ 4xx และเก็บ cookie เอง |
| | [06 · Database checks](06-database.md) | ทำผ่าน API ตรวจความจริงใน DB แบบ read-only |
| | [07 · WebDriver by hand](07-webdriver.md) | คุยกับ Chrome ผ่าน W3C WebDriver ด้วย HTTP + JSON |
| **4 · The Framework** | [08 · Waiting](08-waiting.md) | `wait_until()` และ auto-wait แทน `time.sleep` |
| | [09 · Page objects](09-page-objects.md) | ย้าย selector ทั้งหมดไปไว้ที่เดียว |
| | [10 · Reports for CI](10-reporting.md) | JUnit XML + screenshot เมื่อ test ล้ม |
| | [11 · Conclusion & capstone](11-conclusion.md) | ชุด test เขียวบนระบบดี แดงบน Bug Mode — และเทียบกับเครื่องมือจริง |

ความคืบหน้า: `python tools/vhw_check.py all` แสดงว่าคุณผ่านกี่บทจาก 10 (บท 02–11)

## ต้องรู้อะไรมาก่อน

- Python พื้นฐาน: function, dict/list, exception, import (M08)
- HTTP พื้นฐาน: method, status code, JSON, cookie (M13 §1–2)
- CSS selector และ `data-testid` (M07)

## ทำไมคอร์สนี้ถึงคุ้ม

| คำถามที่มักตอบไม่ได้ | บทที่ตอบ |
|---|---|
| ทำไม CI ถึงรู้ว่า test ล้ม? | 02, 03 |
| `assert` ล้มกับ test error ต่างกันอย่างไร? | 03 |
| fixture ของ pytest ทำงานอย่างไร ทำไม teardown ต้องอยู่หลัง `yield`? | 04 |
| ทำไม test ผ่านรอบแรก แล้วล้มรอบที่ 3? | 05 (บทเรียนจากการสร้างคอร์สนี้เอง) |
| Selenium/Playwright คุยกับ browser อย่างไร? | 07 |
| auto-wait ของ Playwright แก้ปัญหาอะไร? | 08 |
| ทำไม Page Object ไม่ควรมี assertion? | 09 |
| JUnit XML คืออะไร ทำไม CI ทุกเจ้าอ่านได้? | 10 |

## สำหรับผู้สอน

- เฉลย: `tests/very-hard-way/solution/` · คู่มือผู้สอน: [`docs/instructor/very-hard-way-keys.md`](../instructor/very-hard-way-keys.md)
- ตรวจว่าเฉลยผ่านทุก check: `python tools/vhw_check.py all --workspace tests/very-hard-way/solution`
- ตรวจโครงสร้างบทเรียน + ชื่อ check ตรงกับ checker: `python "4. script folder/audit_structure.py" --vhw`

## ที่มาของรูปแบบ

รูปแบบคอร์ส (ลงมือจากล่างขึ้นบน, check อัตโนมัติท้ายทุกขั้น, ตั้งใจให้เจอ error ก่อนแก้, สรุป + แหล่งอ่านต่อท้ายบท) ได้แรงบันดาลใจจากคอร์ส *Kubernetes the (Very) Hard Way* บน iximiuz Labs (REF-142) ซึ่งเองก็ได้แรงบันดาลใจจาก *Kubernetes the Hard Way* ของ Kelsey Hightower — เนื้อหาทั้งหมดในคอร์สนี้เขียนใหม่สำหรับงาน test automation ไม่ได้คัดลอกข้อความจากต้นแบบ

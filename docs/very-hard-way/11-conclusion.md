# 11 · Conclusion & capstone

> ประกอบทุกชิ้นเข้าด้วยกัน พิสูจน์ด้วย Bug Mode แล้วมองย้อนกลับว่าเครื่องมือจริงทำอะไรมากกว่าเรา

**โมดูล:** 4 · The Framework · **เวลา:** ~60 นาที + capstone ส่วนขยายตามเวลาที่มี · **ต้องมี:** ShopLab (T1), chromedriver (T2) · **บทก่อนหน้า:** [10 · Reports for CI](10-reporting.md)

## ภาพรวม

คุณมีเฟรมเวิร์กครบชั้นแล้ว บทนี้ตรวจผลงานทั้งชุดด้วยเกณฑ์เดียวกับที่ทีมจริงควรใช้กับชุด test ของตัวเอง:

1. **เขียวซ้ำได้** บนระบบที่ดี — รันกี่รอบก็เขียว ไม่ทิ้งขยะไว้ทำร้ายรอบถัดไป
2. **แดงจริง** บนระบบที่มีบั๊ก — และแดงหลายชั้น (API, DB, UI)
3. **รายงานที่ CI อ่านได้**

แล้วปิดด้วยการเทียบทีละชิ้นกับเครื่องมือที่ใช้ในคอร์สหลัก

**วัตถุประสงค์:**

- พิสูจน์ว่าชุด test ทั้งหมดเขียวซ้ำได้ และแดงเมื่อระบบมีบั๊กในทุกชั้น
- จับคู่ชิ้นที่สร้างเองกับส่วนของ pytest / Playwright / Selenium / Robot Framework
- ขยายเฟรมเวิร์กด้วยตัวเองโดยไม่มีบทเรียนนำทาง (capstone ส่วนขยาย)

**จบบทนี้คุณจะมี:** ชุด test 14 ตัวที่ผ่าน capstone check และแผนที่ในหัวว่า pytest/Playwright/Robot แต่ละส่วนทำงานอย่างไร

## ขั้นที่ 1 · ชุด test ทั้งหมดบนระบบที่ดี

```powershell
python -m hardway.runner tests --junit report.xml
python -m hardway.runner tests
```

ต้องได้ `0 failed, 0 errors` ทั้งสองรอบ — รอบที่สองคือการพิสูจน์ว่ารอบแรกไม่ได้ทิ้งสถานะที่ทำให้ล้ม (บัญชีถูกล็อก บท 05, stock ลด บท 06)

> ✅ **Check:** `the whole suite is green twice in a row on a clean ShopLab`

## ขั้นที่ 2 · ชุด test บนระบบที่มีบั๊ก

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/config -ContentType application/json -Body '{"bugMode":true}'
python -m hardway.runner tests --junit bugs.xml
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/reset
```

ผลจากเฉลย:

```
FAILED test_api_cart.py::test_cart_rejects_quantity_above_10
       status code for qty 11: expected 400 but got 201
FAILED test_api_cart.py::test_login_error_does_not_reveal_username
       message for unknown user vs wrong password: expected 'Wrong password' but got 'User not found'
FAILED test_db_stock.py::test_cancel_restores_stock
       stock after cancelling: expected 36 but got 33
FAILED test_ui_login.py::test_wrong_password_shows_generic_error
       login error text: expected 'Invalid username or password' but got 'Wrong password'
FAILED test_ui_search.py::test_search_ignores_case
       results for keyboard: expected ['Mechanical Keyboard'] but got []
== 9 passed, 5 failed, 0 errors in 15.42s ==
```

| บั๊ก | จับโดย | ชั้น |
|---|---|---|
| BUG-10 จำนวนในตะกร้าเกิน 10 ได้ | `test_cart_rejects_quantity_above_10` | API |
| BUG-13 ข้อความ login เผยว่ามี username นี้ไหม | `test_login_error_does_not_reveal_username`, `test_wrong_password_shows_generic_error` | API + UI |
| BUG-12 ยกเลิกคำสั่งซื้อแล้ว stock ไม่คืน | `test_cancel_restores_stock` | DB |
| BUG-03 ค้นหาแยกตัวพิมพ์เล็ก/ใหญ่ | `test_search_ignores_case` | UI |

สังเกต: ล้มทั้ง 5 เป็น **failed** ไม่มี **error** — test ทำงานครบ ระบบตอบผิด นี่คือรูปแบบที่อยากเห็นเมื่อระบบมีบั๊กจริง

> ✅ **Check:** `with Bug Mode ON 4+ tests fail across api, db and ui files`

## ขั้นที่ 3 · ย้อนดู: คุณสร้างอะไร และเครื่องมือจริงทำอะไรเพิ่ม

| ชิ้นของเรา | ในเครื่องมือจริง | สิ่งที่เครื่องมือจริงทำเพิ่ม (ตัวอย่าง) |
|---|---|---|
| exit code 0/1/5 (บท 02–03) | pytest ใช้ 0–6 ความหมายคงที่ (REF-150) | แยก interrupted, internal error, usage error |
| `expect_equal` (บท 02) | pytest assertion rewriting (REF-158) | ใช้ `assert` ธรรมดาแล้วยังเห็นค่าของแต่ละส่วนในนิพจน์ |
| runner + `-k` (บท 03) | การค้นหา `test_*.py` / `test_*` ของ pytest (REF-152) | class, parametrize, marker, plugin, รันขนาน (ผ่าน plugin) |
| `@fixture` + `yield` + scope (บท 04) | pytest fixtures (REF-151) | scope `function`/`class`/`module`/`package`/`session`, `conftest.py` หลายระดับ |
| `HttpClient` (บท 05) | `requests`, Playwright `APIRequestContext` (M13) | retry, connection pool, auth หลายแบบ, multipart |
| `query()` read-only (บท 06) | driver ของ DB แต่ละตัว (M14) | connection pool, DB หลายชนิด |
| `Browser` บน W3C WebDriver (บท 07) | Selenium (client ของ protocol เดียวกัน — REF-080) | หลายภาษา หลาย browser, Grid, BiDi |
| auto-wait (บท 08) | Playwright actionability (REF-070) | ตรวจ stable, receives events, not inert เพิ่ม; web-first assertions ที่รอเอง |
| page object (บท 09) | รูปแบบเดียวกันใน M15 / Robot Workbook 3.6 | — (เป็นรูปแบบ ไม่ใช่เครื่องมือ) |
| JUnit XML + screenshot (บท 10) | reporter ของ pytest/Playwright/Robot (M18) | HTML report, trace, video, ประวัติข้ามการรัน |

ทุกแถวคือเหตุผลที่งานจริง **ควรใช้เครื่องมือจริง** — แต่ตอนนี้เมื่อเครื่องมือเหล่านั้นพัง คุณรู้ว่าต้องมองที่ชั้นไหน

## ขั้นที่ 4 · Capstone ส่วนขยาย (เลือกอย่างน้อย 2 ข้อ)

ShopLab มีบั๊กฝังไว้ 13 ตัว ชุด test ของคุณจับได้ 4 ตัว ขยายเฟรมเวิร์กและชุด test ของคุณเอง:

| # | งาน | ใช้ความรู้บท | บั๊กที่อาจจับได้ |
|---|---|---|---|
| E1 | test IDOR: customer A อ่านคำสั่งซื้อของ customer B ต้องไม่ได้ (ใช้ `HttpClient` 2 ตัว) | 05 | BUG-08 |
| E2 | test boundary ค่าส่งฟรีด้วย `POST /api/cart/quote` | 05, M02 | BUG-01 |
| E3 | test เรียงราคาและแบ่งหน้าของ `/api/products` | 05 | BUG-04, BUG-05 |
| E4 | เพิ่ม `parametrize` แบบง่าย: decorator `@cases([...])` ที่ runner ขยายเป็นหลาย test id | 03 | — |
| E5 | เพิ่ม `skip`: exception `Skip` ที่ runner นับแยก และเขียนเป็น `<skipped/>` ใน JUnit XML | 03, 10 | — |
| E6 | `--repeat N` ให้ runner รันทั้งชุด N รอบแล้วรายงาน test ที่ผลไม่คงที่ (flaky detector) | 03, 08 | — |

เกณฑ์ผ่าน capstone ส่วนขยาย: ชุดทั้งหมดยังผ่าน `python ../tools/vhw_check.py 11`, test ใหม่ทุกตัวแดงเมื่อเปิด Bug Mode (ถ้าข้อนั้นระบุบั๊ก) และอธิบายได้ว่าทำไม test ใหม่ไม่ทิ้งขยะไว้

> 💡 ผู้สอน: รายชื่อบั๊กทั้ง 13 ตัวอยู่ที่ `GET /api/test/config?reveal=1` และ `docs/instructor/` — ผู้เรียนควรหาจากการทดสอบ ไม่ใช่จากการเปิดดู

## สรุป — สิ่งที่ควรจำจากทั้งคอร์ส

1. **ภาษาของ CI คือ exit code** — ทุกอย่างอื่นเป็นของแถมให้คน
2. **failed ≠ error** — ตัวหนึ่งชี้ไปที่ระบบ อีกตัวชี้ไปที่ test/environment
3. **cleanup เป็นหน้าที่ของ runner** ไม่ใช่ของ test
4. **test data ที่ใช้ร่วมกันคือระเบิดเวลา** — บัญชีถูกล็อกและ stock ที่ลดลงเป็นสิ่งที่เราเจอจริงระหว่างสร้างคอร์สนี้
5. **รอเงื่อนไข ไม่ใช่รอเวลา** — และเงื่อนไขต้องเป็นเท็จก่อนเหตุการณ์
6. **test ที่ไม่เคยเห็นแดง ยังพิสูจน์อะไรไม่ได้** — Bug Mode, mutation, หรือแค่แก้ค่าคาดหวังให้ผิดชั่วคราว

## ทบทวน

1. ชุด test ผ่านรอบแรก แต่ล้มรอบที่สองบนระบบเดิม ปัญหาอยู่ที่ระบบหรือที่ test? ให้เหตุผล
2. ทำไมเกณฑ์ capstone ต้องการ test ที่ล้มใน **3 ไฟล์ขึ้นไป** (API, DB, UI) ไม่ใช่แค่ 4 test ในไฟล์เดียว?
3. เลือก 1 แถวในตารางขั้นที่ 3 แล้วอธิบายว่าถ้าเครื่องมือจริงในแถวนั้นทำงานผิด คุณจะเริ่มสืบจากตรงไหน โดยอ้างสิ่งที่สร้างในบทนั้น

<details>
<summary>เฉลย</summary>

1. ส่วนใหญ่อยู่ที่ **test** — ระบบเดิม ข้อมูลเริ่มต้นเดิม แต่ผลต่างกัน แปลว่ารอบแรกทิ้งสถานะไว้ (ข้อมูลร่วม, teardown หาย) ถ้าเป็นบั๊กของระบบจริงมักล้มตั้งแต่รอบแรก
2. บั๊กแต่ละชนิดมองเห็นจากชั้นต่างกัน (BUG-12 เห็นจาก DB, BUG-03 เห็นจาก UI) — ชุด test ที่ครอบคลุมชั้นเดียวจะพลาดบั๊กทั้งกลุ่ม เกณฑ์นี้บังคับให้มีหลักฐานว่าทุกชั้นทำงาน
3. (ตัวอย่าง) Playwright คลิกแล้ว timeout "element is not enabled": จากบท 08 รู้ว่ามันรอ actionability ก่อนคลิก → ดูว่า element disabled อยู่จริงไหม รออะไรอยู่ใน trace — ไม่ใช่เพิ่ม `waitForTimeout`
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M09](../modules/M09-playwright-fundamentals.md) · [M10](../modules/M10-playwright-advanced.md) — Playwright
- [M11](../modules/M11-robot-framework-fundamentals.md) · [M12](../modules/M12-robot-framework-advanced.md) — Robot Framework
- [M15 · Framework architecture](../modules/M15-framework-architecture.md) — ออกแบบเฟรมเวิร์กจริงสำหรับทีม
- [M22 · Capstone & career](../modules/M22-capstone-and-career.md) — capstone หลักของคอร์ส

## อ้างอิง

- REF-070 — Playwright docs: Auto-waiting / Actionability
- REF-080 — W3C WebDriver Level 1
- REF-150 — pytest docs: exit codes
- REF-151 — pytest docs: fixtures
- REF-152 — pytest docs: test discovery
- REF-158 — pytest docs: assertion rewriting

---

[← 10 · Reports for CI](10-reporting.md) · [สารบัญ](README.md)

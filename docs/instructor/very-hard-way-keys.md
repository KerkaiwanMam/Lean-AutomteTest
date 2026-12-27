# Spoiler — คู่มือผู้สอน: Test Automation the (Very) Hard Way

> สำหรับผู้สอนเท่านั้น คอร์ส: [`docs/very-hard-way/`](../very-hard-way/README.md)

## ไฟล์ที่เกี่ยวข้อง

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| `tests/very-hard-way/solution/` | เฉลยสภาพสุดท้าย (หลังบท 10) — `hardway/` + `tests/` + `first_check.py` |
| `tools/vhw_check.py` | check อัตโนมัติ 43 ข้อใน 10 บท (02–11) |
| `4. script folder/audit_structure.py --vhw` | ตรวจโครงบทเรียน และชื่อ check ในบทเรียนตรงกับ checker |

```powershell
npm --prefix practice-app start                    # T1
chromedriver --port=9515                           # T2
python tools/vhw_check.py all --workspace tests/very-hard-way/solution
```

ผลล่าสุด (2026-12-20, Windows 11, Python 3.13.14, Chrome/chromedriver 159): 10/10 บท, 43/43 check, ~2.5 นาที นอกจากนี้ได้สร้าง workspace ทีละบทตามข้อความในบทเรียน (02 → 10) แล้วรัน check ทุกบท ผ่านครบเช่นกัน

## เฉลยระหว่างทาง

เฉลยใน repo คือสภาพ **สุดท้าย** บางไฟล์ในบทแรก ๆ จึงต่างจากเฉลย:

| ไฟล์ | สภาพในบทแรก | เปลี่ยนในบท |
|---|---|---|
| `hardway/runner.py` | บท 03 ไม่มี fixture | 04 (fixture), 10 (`--junit`, `CURRENT`, `__main__`) |
| `hardway/webdriver.py` | บท 07 ไม่รอ (`click`/`type`/`text` ตรง ๆ) | 08 (auto-wait) |
| `tests/test_ui_login.py` | บท 07 มี selector + `poll()` | 08 (`wait_until`), 09 (`LoginPage`) |
| `tests/test_ui_lab.py` | บท 08 มี selector | 09 (`LabPage`) |
| `tests/fixtures.py` | บท 04 มีแค่ `base_url` | 05 (`api`, `customer`), 06 (`cod_order`), 07 (`browser`, `driver`), 10 (screenshot) |

## ปัญหาที่ผู้เรียนมักเจอ (คาดการณ์จากการสร้างเฉลย — ยังไม่ได้ pilot)

| อาการ | สาเหตุ | บท |
|---|---|---|
| check 03 ไม่เจอบรรทัดสรุป | รูปแบบ `N passed, N failed, N errors` ไม่ตรง | 03 |
| teardown ไม่ทำงานเมื่อ test ล้ม | `manager.finish` อยู่ใน `try` เดียวกับ test | 04 |
| `ImportError: cannot import name ... from http` | ตั้งชื่อไฟล์ `hardway/http.py` | 05 |
| API test ผ่าน 2–3 รอบแล้วล้ม "Account is locked" | ใช้ user seed (`jane`) กับรหัสผิด — REQ-AUTH-05 ล็อกหลัง 5 ครั้ง | 05 |
| `unable to open database file` | `SHOPLAB_DB` ไม่ถูก / workspace ไม่ได้อยู่ที่ root ของ repo | 06 |
| stock ลดทุกการรัน | สร้างคำสั่งซื้อโดยไม่ยกเลิก (ไม่มี `cod_order` teardown) | 06 |
| `session not created` | chromedriver กับ Chrome คนละ major version | 07 |
| login test ผ่านทันทีแม้ login พัง | `wait_for_url(base_url + "/")` ตรงกับ `/login` ด้วย | 08 |
| ไม่มี screenshot | กับดัก `python -m` โหลด runner 2 ครั้ง | 10 |

## เกณฑ์ capstone

- check บท 11 ผ่าน (เขียว 2 รอบ + Bug Mode แดง 4+ test ใน 3+ ไฟล์)
- ส่วนขยายอย่างน้อย 2 ข้อจาก E1–E6; ข้อ E1–E3 ต้องแดงเมื่อเปิด Bug Mode
- ผู้เรียนอธิบายได้ว่า test ใหม่เก็บกวาดอะไร และทำไมไม่ทิ้งขยะไว้

## สิ่งที่ยังไม่ได้ทำ

- ยังไม่ได้ pilot กับผู้เรียน (เวลาต่อบทเป็นค่าประมาณ)
- ยังไม่ได้ลองบน Linux/macOS (คำสั่งในบทเรียนเขียนแบบ PowerShell; checker และเฉลยเป็น Python ล้วน)
- ตัวอย่าง GitLab job ในบท 10 ยังไม่ได้รันจริง

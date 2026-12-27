# 02 · Assertions & exit codes

> test อัตโนมัติที่เล็กที่สุด คือโปรแกรมที่ exit code บอกว่าผ่านหรือไม่ผ่าน

**โมดูล:** 2 · The Engine · **เวลา:** ~45 นาที · **ต้องมี:** ShopLab (T1) · **บทก่อนหน้า:** [01 · Tips & Tricks](01-tips.md) · **บทถัดไป:** [03 · The test runner](03-runner.md)

## ภาพรวม

ก่อนจะมี runner, fixture หรือ report เราต้องตอบคำถามพื้นฐานที่สุดก่อน: **คอมพิวเตอร์รู้ได้อย่างไรว่า test ผ่าน?** คำตอบไม่ใช่ข้อความ "PASS" บนจอ — คนอ่านข้อความ แต่ CI อ่าน **exit code**

**วัตถุประสงค์:**

- เขียน test ที่สื่อผลผ่าน exit code (0 = ผ่าน, ไม่ใช่ 0 = ไม่ผ่าน)
- เห็นว่า exception ที่ไม่ถูกจับก็ทำให้ exit code ไม่ใช่ 0 เช่นกัน
- เขียน assertion ที่ข้อความ error อธิบายตัวเองได้ โดยไม่ต้องเปิดโค้ด

**จบบทนี้คุณจะมี:** `first_check.py` และ `hardway/asserts.py`

## exit code คืออะไร

ทุกโปรแกรมที่จบการทำงานจะคืนตัวเลขหนึ่งตัวให้ระบบปฏิบัติการ เอกสาร Python ระบุว่า 0 ถือเป็น "successful termination" และค่าอื่นเป็น "abnormal termination" ในสายตาของ shell (REF-149)

```
python first_check.py  ──► exit code ──►  0 : CI ทำขั้นต่อไป (build เขียว)
                                         ≠0 : CI หยุด pipeline (build แดง)
```

GitHub Actions, GitLab CI, Jenkins — ทั้งหมดตัดสิน "ขั้นนี้ผ่านไหม" จากตัวเลขนี้ ข้อความที่พิมพ์ออกจอเป็นแค่ของแถมให้คนอ่าน

## ขั้นที่ 1 · test ตัวแรก: ShopLab ยังมีชีวิตไหม

สร้าง `vhw-workspace/first_check.py`:

```python
"""The smallest automated test: a program whose exit code says pass (0) or fail (not 0)."""
import json
import os
import sys
import urllib.request

BASE_URL = os.environ.get("BASE_URL", "http://localhost:3000")

with urllib.request.urlopen(BASE_URL + "/api/health", timeout=5) as resp:
    body = json.loads(resp.read())

if resp.status != 200 or body.get("status") != "ok":
    print(f"FAIL: expected 200 and status 'ok', got {resp.status} and {body!r}")
    sys.exit(1)
print("PASS: ShopLab is healthy")
```

รันแล้วดู exit code ทันที (PowerShell เก็บไว้ใน `$LASTEXITCODE`, bash ใน `$?`):

```powershell
python first_check.py
$LASTEXITCODE
```

```
PASS: ShopLab is healthy
0
```

> ✅ **Check:** `ShopLab answers at BASE_URL`
>
> ✅ **Check:** `first_check.py exits 0 against a healthy ShopLab`

## ขั้นที่ 2 · ทำให้มันพัง (โดยตั้งใจ)

test ที่ไม่เคยเห็นตัวเองล้ม ยังพิสูจน์อะไรไม่ได้ ชี้ไปที่ port ที่ไม่มีใครฟังอยู่:

```powershell
$env:BASE_URL = "http://localhost:9"
python first_check.py
$LASTEXITCODE
Remove-Item Env:BASE_URL
```

> ⚠️ คำสั่งนี้จะล้มเหลว — และนั่นคือสิ่งที่เราต้องการเห็น

```
Traceback (most recent call last):
  ...
urllib.error.URLError: <urlopen error [WinError 10061] No connection could be made because the target machine actively refused it>
1
```

สังเกต 2 เรื่อง:

1. โค้ดเราไม่มี `sys.exit(1)` ในเส้นทางนี้เลย แต่ exit code ก็ยังเป็น `1` — **exception ที่ไม่มีใครจับ ทำให้ Python จบด้วย exit code ไม่ใช่ 0 เสมอ** นี่คือเหตุผลที่ `assert` ธรรมดาก็ใช้เป็น test ได้
2. ถ้าเรา hard-code `http://localhost:3000` ไว้ เราจะทดลองแบบนี้ไม่ได้เลย และ CI ที่รัน ShopLab ที่ port อื่นก็ใช้ test เราไม่ได้ — นี่คือเหตุผลที่ทุกบทอ่าน `BASE_URL` จาก environment

> ✅ **Check:** `first_check.py exits non-zero when the check cannot pass`

<details>
<summary>🏛️ เบื้องหลัง: Linux/macOS เห็น error ต่างจากนี้</summary>

บน Linux ข้อความจะเป็น `[Errno 111] Connection refused` แทน `WinError 10061` — ต้นเหตุเดียวกัน (ไม่มีโปรแกรมรอรับที่ port นั้น) แต่ระบบปฏิบัติการตั้งชื่อต่างกัน exit code ยังเป็น `1` เหมือนกัน
</details>

## ขั้นที่ 3 · `assert` ธรรมดาไม่พอ

Python มี `assert` ในตัว ลองใน REPL:

```python
>>> status = 500
>>> assert status == 200
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AssertionError
```

`AssertionError` เปล่า ๆ ไม่บอกเลยว่า **คาดหวังอะไร และได้อะไร** — ตอนตี 2 ที่ build แดงใน CI คุณจะได้แค่บรรทัดนี้ pytest แก้ปัญหานี้ด้วย *assertion rewriting*: ใช้ import hook เขียน `assert` ในไฟล์ test ใหม่ตอน import เพื่อแสดงค่าของแต่ละส่วนในนิพจน์ (REF-158) — เราจะทำแบบง่ายกว่า คือเขียน function ที่สร้างข้อความเอง

สร้าง `hardway/asserts.py`:

```python
"""Assertions that explain themselves."""


def expect_equal(actual, expected, what="value"):
    """Fail with a message that shows both sides, so the report alone explains the failure."""
    if actual != expected:
        raise AssertionError(f"{what}: expected {expected!r} but got {actual!r}")
```

ลอง:

```python
>>> from hardway.asserts import expect_equal
>>> expect_equal(500, 200, "status code")
AssertionError: status code: expected 200 but got 500
```

ใช้ `!r` (repr) ไม่ใช่ `str` — เพื่อให้เห็นความต่างระหว่าง `200` กับ `'200'` หรือ `'ok'` กับ `'ok '` ซึ่งเป็นต้นเหตุ test ล้มที่หาง่ายที่สุดเมื่อเห็น และหายากที่สุดเมื่อไม่เห็น

> ✅ **Check:** `expect_equal() passes on equal values and explains a mismatch`

## ขั้นที่ 4 · assertion อีก 2 ตัว

เพิ่มใน `hardway/asserts.py`:

```python
def expect_true(condition, message="expected a true condition"):
    if not condition:
        raise AssertionError(message)


def expect_in(member, container, what="value"):
    if member not in container:
        raise AssertionError(f"{what}: expected {member!r} to be in {container!r}")
```

> ✅ **Check:** `expect_true() and expect_in() raise AssertionError`

<details>
<summary>💡 Hint: ทำไมต้อง raise <code>AssertionError</code> ไม่ใช่ exception ชนิดอื่น</summary>

บทถัดไป runner จะแยก **failure** (ระบบตอบไม่ตรงที่คาด = `AssertionError`) ออกจาก **error** (test เองพัง เช่น `KeyError`, `ConnectionError`) ถ้า assertion ของคุณโยน `ValueError` runner จะนับเป็น error และรายงานผิดประเภท
</details>

## เรื่องเดียวกันใน Playwright และ Robot

สิ่งที่บทนี้สร้างมีอยู่ในเครื่องมือจริงทั้งสองตัว แค่ชื่อต่างกัน (โค้ดตัวอย่างทั้งหมดมาจากชุด test ของ ShopLab ในโปรเจกต์นี้):

| ที่เราสร้าง | Playwright | Robot Framework (Browser library) |
|---|---|---|
| `expect_equal(actual, expected, what)` | `expect(...).toHaveText(...)`, `expect(...).toBe(...)` | `Get Text    <locator>    ==    <ข้อความ>`, `Should Be Equal` |
| exit code 0 = ผ่าน, 1 = มี test ล้ม | exit code 1 เมื่อมี test ล้ม | exit code = **จำนวน** test ที่ล้ม (1–249; 250 = 250 ตัวขึ้นไป) |

ตรวจข้อความ error ของหน้า login — `tests/playwright/tests/ui/auth.spec.ts`:

```typescript
await expect(loginPage.error).toHaveText('Invalid username or password');
```

`tests/robot/resources/pages/login_page.resource`:

```robotframework
Login Should Fail With
    [Arguments]    ${message}
    Get Text    ${LOGIN_ERROR}    ==    ${message}
```

**ความต่างที่ควรรู้:**

- `expect_equal` ของเราตรวจ **ครั้งเดียว** ส่วน `expect(locator)` ของ Playwright ดึง element มาตรวจซ้ำจนผ่านหรือหมดเวลา (ค่าตั้งต้น 5 วินาที, REF-094) และ `Get Text ... ==` ของ Browser library ก็ลองซ้ำตาม `retry_assertions_for` (ค่าตั้งต้น 1 วินาที, REF-022) — การ "ตรวจซ้ำจนกว่าจะผ่าน" คือเรื่องของบท 08
- exit code: เราวัดจริงในโปรเจกต์นี้ — Playwright 1.65.0 มี test ล้ม 2 ตัวคืน `1`; Robot Framework 7.5.1 มี test ล้ม 2 ตัวคืน `2` ตามตาราง return codes ใน User Guide (REF-021) ทั้งสองแบบ CI อ่านเหมือนกัน: ไม่ใช่ 0 = แดง

## สรุป

- **exit code คือภาษาที่ CI เข้าใจ** — 0 ผ่าน ไม่ใช่ 0 ไม่ผ่าน (REF-149)
- exception ที่ไม่ถูกจับ = exit code ไม่ใช่ 0 โดยอัตโนมัติ
- assertion ที่ดีต้องบอก **what / expected / actual** ในบรรทัดเดียว
- test ต้องเคยถูกเห็นว่าล้มได้ ไม่อย่างนั้นยังไม่รู้ว่ามันตรวจอะไรจริง
- อ่าน URL จาก environment ตั้งแต่ test ตัวแรก

## ทบทวน

1. script หนึ่งพิมพ์ `FAIL` แต่จบด้วย `sys.exit(0)` CI จะแสดงผลอย่างไร และทำไมนี่อันตราย?
2. `assert resp.status == 200` กับ `expect_equal(resp.status, 200, "status code")` ต่างกันอย่างไรเมื่อ test ล้มใน CI?
3. ทำไม `expect_equal` ใช้ `{expected!r}` แทน `{expected}`?

<details>
<summary>เฉลย</summary>

1. CI แสดง **เขียว** เพราะตัดสินจาก exit code (0) ไม่ได้อ่านข้อความ อันตรายเพราะเป็น "false green" — ทีมเชื่อว่าระบบดีทั้งที่ test เห็นปัญหาแล้ว
2. แบบแรกได้ `AssertionError` เปล่า (ไม่บอกค่าจริง) แบบหลังได้ `status code: expected 200 but got 500` — อ่าน log อย่างเดียวก็เริ่มสืบได้
3. `repr` แสดงชนิดและช่องว่างที่มองไม่เห็น เช่น `'200'` (string) ต่างจาก `200` (int), `'ok '` มีช่องว่างท้าย
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M08 · Programming for Testers](../modules/M08-programming-for-testers.md) — exception, `try/except`
- [M18 · CI/CD & Reporting](../modules/M18-ci-cd-reporting.md) — CI ใช้ exit code ตัดสิน job อย่างไร

## อ้างอิง

- REF-149 — Python docs: `sys.exit` (0 = successful termination, nonzero = abnormal)
- REF-144 — Python docs: `urllib.request`
- REF-158 — pytest docs: how to write and report assertions (assertion rewriting)

---

[← 01 · Tips & Tricks](01-tips.md) · [03 · The test runner →](03-runner.md)

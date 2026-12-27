# 03 · The test runner

> โปรแกรมที่หา test เอง รันทีละตัว แยก "ล้ม" ออกจาก "พัง" และสรุปผลเป็น exit code เดียว

**โมดูล:** 2 · The Engine · **เวลา:** ~75 นาที · **ต้องมี:** ShopLab (T1) · **บทก่อนหน้า:** [02 · Assertions & exit codes](02-assertions.md) · **บทถัดไป:** [04 · Fixtures](04-fixtures.md)

## ภาพรวม

`first_check.py` ใช้ได้กับ test ตัวเดียว แต่ชุด test จริงมีเป็นร้อย ถ้าแต่ละตัวเป็น script แยก ใครจะรันทั้งหมด? ใครนับว่าผ่านกี่ตัว? ถ้าตัวที่ 3 พัง ตัวที่ 4–100 จะได้รันไหม? นี่คืองานของ **test runner**

**วัตถุประสงค์:**

- ค้นหา test ตามแบบแผนชื่อ (`test_*.py`, `def test_*`) — แบบเดียวกับ pytest (REF-152)
- แยก test แต่ละตัวออกจากกัน: ตัวหนึ่งพัง ตัวอื่นยังรัน
- แยก **failed** (assertion ไม่ผ่าน) กับ **error** (test เองพัง) และไฟล์ที่ import ไม่ได้
- คืน exit code ที่มีความหมาย: 0 / 1 / 5 (ตามแบบ pytest, REF-150)
- เลือกรันบางตัวด้วย `-k`

**จบบทนี้คุณจะมี:** `hardway/runner.py` ที่รันด้วย `python -m hardway.runner tests` และ `tests/test_smoke.py`

## runner ทำอะไรบ้าง

```
python -m hardway.runner tests -k health
        │
        ├─ 1. collect   หาไฟล์ tests/test_*.py
        ├─ 2. import    โหลดแต่ละไฟล์เป็น module      (import พัง → 1 error, ไปต่อ)
        ├─ 3. select    เลือก function ชื่อ test_*     (กรองด้วย -k)
        ├─ 4. run       เรียกทีละตัวใน try/except      (AssertionError → failed, อื่น ๆ → error)
        ├─ 5. report    พิมพ์ผลทีละตัว + บรรทัดสรุป
        └─ 6. exit      0 ผ่านหมด · 1 มีล้ม/พัง · 5 ไม่เจอ test เลย
```

## ขั้นที่ 1 · runner รุ่น 0: แค่หาแล้วเรียก

สร้างโฟลเดอร์ทดลอง `demo/test_demo.py` (ไม่ใช่ใน `tests/`):

```python
def test_pass_first():
    pass


def test_fails():
    assert 1 == 2, "one is not two"


def test_errors():
    return 1 / 0


def test_pass_last():
    pass
```

แล้วเขียน runner ที่ง่ายที่สุดที่ทำได้ `hardway/runner_v0.py`:

```python
"""Version 0: find test files, call every test_ function. (No isolation yet.)"""
import importlib.util
import pathlib
import sys

target = pathlib.Path(sys.argv[1])
for path in sorted(target.glob("test_*.py")):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for name, func in vars(module).items():
        if name.startswith("test_") and callable(func):
            func()
            print(f"PASSED {path.name}::{name}")
```

`importlib.util` 3 บรรทัดนั้นคือ "import ไฟล์นี้จาก path" — ทำแบบนี้เพราะชื่อไฟล์ test ไม่ได้อยู่ใน package ที่ `import` ปกติหาเจอ ส่วน `vars(module)` คืน dict ของทุกชื่อใน module **ตามลำดับที่ประกาศ**

```powershell
python -m hardway.runner_v0 demo
```

> ⚠️ คำสั่งนี้จะล้มเหลว — อ่านผลให้ละเอียด

```
Traceback (most recent call last):
  ...
  File "...\demo\test_demo.py", line 6, in test_fails
    assert 1 == 2, "one is not two"
AssertionError: one is not two
PASSED test_demo.py::test_pass_first
```

test 4 ตัว แต่เห็นผลแค่ 2: `test_errors` และ `test_pass_last` **ไม่เคยถูกรันเลย** เพราะ exception ตัวแรกฆ่า runner ทั้งตัว ใน CI จริงหมายความว่า test ตัวแรกที่ล้มจะซ่อนผลของ test ที่เหลือทั้งหมด

<details>
<summary>🏛️ เบื้องหลัง: ทำไม traceback ขึ้นก่อนบรรทัด PASSED</summary>

traceback เขียนลง **stderr** ส่วน `print` เขียนลง **stdout** สองช่องทางนี้มี buffer แยกกัน terminal จึงอาจแสดงสลับลำดับ — เป็นเหตุผลที่ runner จริงเก็บผลไว้ก่อนแล้วพิมพ์รวมทีเดียว
</details>

## ขั้นที่ 2 · runner จริง: แยกแต่ละ test ออกจากกัน

ลบ `runner_v0.py` แล้วสร้าง `hardway/runner.py`:

```python
"""The test runner.

    python -m hardway.runner tests                  # every tests/test_*.py
    python -m hardway.runner tests/test_smoke.py    # one file
    python -m hardway.runner tests -k health        # only tests whose id contains "health"

Exit codes: 0 all passed · 1 at least one failure or error · 5 no tests collected.
"""
import argparse
import importlib.util
import pathlib
import sys
import time
import traceback


def load_module(path):
    """Import a .py file by path; its folder goes on sys.path so `from pages.x import Y` works."""
    folder = str(path.parent.resolve())
    if folder not in sys.path:
        sys.path.insert(0, folder)
    spec = importlib.util.spec_from_file_location(f"hardway_tests.{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def collect(target):
    target = pathlib.Path(target)
    folder = target if target.is_dir() else target.parent
    files = sorted(folder.glob("test_*.py")) if target.is_dir() else [target]
    return folder, files


def run_one(test_id, func):
    started = time.perf_counter()
    outcome, message = "passed", ""
    try:
        func()
    except AssertionError as exc:
        outcome, message = "failed", str(exc) or "assertion failed"
    except Exception as exc:  # any other exception is an error, not a failure
        outcome, message = "error", f"{type(exc).__name__}: {exc}"
    return {"id": test_id, "outcome": outcome, "message": message,
            "time": time.perf_counter() - started}
```

หัวใจอยู่ที่ `run_one`: **ทุก test อยู่ใน `try` ของตัวเอง** ผลลัพธ์ถูกเก็บเป็น dict แทนการปล่อย exception ออกไป

| outcome | เกิดเมื่อ | ความหมายสำหรับทีม |
|---|---|---|
| `passed` | function จบโดยไม่มี exception | ระบบทำตามที่คาด |
| `failed` | `AssertionError` | **ระบบอาจมีบั๊ก** — ตอบไม่ตรงที่คาด |
| `error` | exception อื่น (`KeyError`, `TimeoutError`, ...) | **test หรือสภาพแวดล้อมพัง** — ยังไม่รู้ว่าระบบถูกหรือผิด |

> 💡 การแยก failed/error สำคัญในชีวิตจริง: failed 10 ตัว = ไปคุยกับ developer; error 10 ตัว = ไปดู environment / test data ก่อน รูปแบบ JUnit XML ก็แยก `<failure>` (assertion/check ไม่ผ่าน) กับ `<error>` (เกิด error ที่ไม่คาดคิดระหว่างรัน) ไว้แบบเดียวกัน (REF-156, บท 10)
>
> pytest แบ่งต่างจากเราเล็กน้อย: ตัวอย่างในเอกสารแสดง `assert` ที่ล้ม **ใน fixture** เป็น `ERROR at setup` และ `assert` ที่ล้มในตัว test เป็น `FAILED` (REF-157) — คือ pytest ดูว่า **ล้มตรงไหน** ส่วน runner ของเราดูว่า **ล้มด้วย exception ชนิดไหน** ทั้งสองแบบมีเหตุผล แค่ต้องรู้ว่าเครื่องมือที่ใช้นับแบบไหน

ต่อท้ายไฟล์เดียวกัน:

```python
def run(target, keyword=None, out=sys.stdout):
    started = time.perf_counter()
    folder, files = collect(target)
    results = []
    for path in files:
        try:
            module = load_module(path)
        except Exception:  # a broken file is one error, the run goes on
            results.append({"id": f"{path.name}::<import>", "outcome": "error",
                            "message": traceback.format_exc().strip().splitlines()[-1], "time": 0.0})
            continue
        for name, func in vars(module).items():
            if not (name.startswith("test_") and callable(func)):
                continue
            test_id = f"{path.name}::{name}"
            if keyword and keyword not in test_id:
                continue
            results.append(run_one(test_id, func))

    for r in results:
        print(f"{r['outcome'].upper():6} {r['id']}", file=out)
        if r["message"]:
            print(f"       {r['message']}", file=out)
    counts = {k: sum(r["outcome"] == k for r in results) for k in ("passed", "failed", "error")}
    elapsed = time.perf_counter() - started
    print(f"== {counts['passed']} passed, {counts['failed']} failed, {counts['error']} errors "
          f"in {elapsed:.2f}s ==", file=out)
    if not results:
        return 5
    return 0 if counts["failed"] == counts["error"] == 0 else 1


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m hardway.runner")
    parser.add_argument("target", help="a folder of test_*.py files, or one file")
    parser.add_argument("-k", dest="keyword", help="run only tests whose id contains this text")
    args = parser.parse_args(argv)
    return run(args.target, args.keyword)


if __name__ == "__main__":
    sys.exit(main())
```

รันกับ `demo` อีกครั้ง:

```powershell
python -m hardway.runner demo
$LASTEXITCODE
```

```
PASSED test_demo.py::test_pass_first
FAILED test_demo.py::test_fails
       one is not two
ERROR  test_demo.py::test_errors
       ZeroDivisionError: division by zero
PASSED test_demo.py::test_pass_last
== 2 passed, 1 failed, 1 errors in 0.00s ==
1
```

ครบ 4 ตัว แยกประเภทถูก และ exit code เป็น 1

> ✅ **Check:** `runner finds test_* functions in test_*.py files only`
>
> ✅ **Check:** `a failure or an error does not stop the other tests`

> ⚠️ บรรทัดสรุปต้องเป็นรูปแบบ `N passed, N failed, N errors` ตรงตัว — checker อ่านบรรทัดนี้ (เหมือนที่ CI plugin อ่าน output ของ runner จริง)

## ขั้นที่ 3 · ไฟล์เสีย และการรันที่ไม่เจออะไรเลย

ลองสร้างไฟล์ที่ syntax ผิด `demo/test_broken.py` มีบรรทัดเดียว `def test_x(:` แล้วรัน:

```
ERROR  test_broken.py::<import>
       SyntaxError: invalid syntax
PASSED test_demo.py::test_pass_first
...
```

ไฟล์เสีย 1 ไฟล์ = error 1 รายการ ไฟล์อื่นยังรันต่อ (ลบไฟล์นี้ทิ้งเมื่อดูเสร็จ)

แล้วกรณีที่ **ไม่เจอ test เลย**? เช่นพิมพ์ path ผิด หรือ `-k` ไม่ตรงกับอะไร ถ้า runner คืน 0 CI จะเขียวทั้งที่ไม่ได้ทดสอบอะไร — pytest จึงกำหนด exit code 5 ไว้สำหรับ "No tests were collected" (REF-150) runner ของเราทำแบบเดียวกันด้วย `if not results: return 5`

```powershell
mkdir empty; python -m hardway.runner empty; $LASTEXITCODE
```

```
== 0 passed, 0 failed, 0 errors in 0.00s ==
5
```

> ✅ **Check:** `a file that cannot be imported counts as an error, not a crash`
>
> ✅ **Check:** `an empty run exits with code 5`
>
> ✅ **Check:** `-k selects tests by name`

<details>
<summary>💡 Hint: check ของ -k ล้ม</summary>

checker รัน `-k pass_` กับไฟล์แบบ `demo` และคาดว่าได้ `2 passed, 0 failed, 0 errors` — ตรวจว่าเทียบ `keyword in test_id` (id เต็ม `test_mixed.py::test_pass_first`) ไม่ใช่เทียบกับชื่อไฟล์อย่างเดียว
</details>

## ขั้นที่ 4 · test ชุดแรกในโฟลเดอร์ tests

สร้าง `tests/test_smoke.py`:

```python
"""The first test file the runner discovers."""
import json
import os
import urllib.request

from hardway.asserts import expect_equal, expect_true

BASE = os.environ.get("BASE_URL", "http://localhost:3000")


def get_json(path):
    with urllib.request.urlopen(BASE + path, timeout=5) as resp:
        return resp.status, json.loads(resp.read())


def test_health_is_ok():
    status, body = get_json("/api/health")
    expect_equal(status, 200, "status code")
    expect_equal(body["status"], "ok", "health status")


def test_catalog_has_products():
    _, body = get_json("/api/products")
    expect_true(body["total"] > 0, f"expected products in the catalog, got total={body['total']}")
```

`get_json` ขึ้นต้นด้วย `get_` ไม่ใช่ `test_` → runner ข้าม เป็น helper ธรรมดา

```powershell
python -m hardway.runner tests
```

> ✅ **Check:** `tests/test_smoke.py passes`

## เรื่องเดียวกันใน Playwright และ Robot

| ที่เราสร้าง | Playwright | Robot Framework |
|---|---|---|
| หา `test_*.py` และ `def test_*` | หาไฟล์ที่ตรงกับ `**/*.@(spec\|test).?(c\|m)[jt]s?(x)` ใต้ `testDir` (ค่าตั้งต้น, REF-163) — โปรเจกต์นี้ตั้ง `testDir: './tests'` และ `testMatch` แยกตาม project | `robot tests` — ชี้โฟลเดอร์ แล้วรันไฟล์ `.robot` ข้างใน (แบบที่ CI ของโปรเจกต์นี้ใช้) |
| `-k keyword` | `--grep` / `-g` (regular expression, REF-168) | `--test` (ตามชื่อ), `--include` (ตาม tag) (REF-021) |
| บรรทัดสรุป `N passed, N failed, N errors` | reporter `list` / `line` เช่น `2 failed` `1 passed (3.0s)` | สรุปท้าย console + `report.html` |
| ไม่มี test ให้รัน → exit 5 | `Error: No tests found` → exit **1** | `[ ERROR ] ... contains no tests matching ...` → exit **252** |

เลือก test ด้วย tag — `tests/playwright/package.json` และ `auth.spec.ts`:

```typescript
"test:smoke": "playwright test --grep @smoke",

test('customer can log in and log out @smoke', async ({ page, loginPage, freshUser }) => {
```

`tests/robot/tests/ui/01_login.robot` (รันด้วย `robot --include smoke tests`):

```robotframework
Valid Customer Can Log In And Out
    [Tags]    smoke
```

**ความต่างที่ควรรู้:**

- กรณี "ไม่มี test" เราวัดจริง: Playwright 1.65.0 คืน 1 (เท่ากับกรณี test ล้ม) ส่วน Robot Framework 7.5.1 คืน 252 ซึ่ง User Guide ระบุว่าเป็น "invalid data or command line option" (REF-021) — ทั้งคู่ทำให้ CI แดงเหมือน exit 5 ของเรา แต่ Playwright แยกไม่ออกจาก exit code ว่า "ล้ม" หรือ "ไม่มี test" ต้องอ่าน output
- runner ของเราแยก **failed** (assertion) กับ **error** (exception อื่น) เอง ใน JUnit XML ก็แยก `<failure>` กับ `<error>` (บท 10)

## สรุป

- runner = collect → import → select → run (แยกทีละตัว) → report → exit code
- **failed** = ระบบตอบไม่ตรง · **error** = test/สภาพแวดล้อมพัง — คนละการตัดสินใจ
- ไฟล์ import ไม่ได้ต้องเป็น error 1 รายการ ไม่ใช่ทำให้ทั้งชุดหยุด
- "ไม่เจอ test" ต้องไม่ใช่ exit 0 (pytest ใช้ 5)
- การตั้งชื่อ (`test_*.py`, `test_*`) คือสัญญาระหว่างคนเขียน test กับ runner

## ทบทวน

1. ทำไม runner รุ่น 0 ถึงอันตรายกว่าการ "ไม่มี runner" ในบางแง่?
2. test ตัวหนึ่งล้มด้วย `KeyError: 'items'` ควรนับเป็น failed หรือ error และทีมควรทำอะไรต่อ?
3. ทีมตั้ง CI ให้รัน `python -m hardway.runner test` (พิมพ์ผิด ไม่มี s) ถ้า runner คืน 0 เมื่อไม่เจอ test จะเกิดอะไรขึ้น?

<details>
<summary>เฉลย</summary>

1. เพราะมันให้ภาพที่ไม่ครบโดยไม่บอก — เห็น traceback ตัวแรกแล้วคิดว่ามีปัญหาจุดเดียว ทั้งที่ test ที่เหลือไม่เคยถูกรัน
2. **error** — `KeyError` ไม่ใช่ `AssertionError` อาจเกิดจาก API เปลี่ยนรูปแบบ response หรือ test อ่าน key ผิด ต้องดู response จริงก่อนสรุปว่าเป็นบั๊กของระบบ
3. `test` ไม่มีไฟล์ test → 0 test → exit 0 → build **เขียวตลอดไป** โดยไม่มีใครรู้ exit code 5 ทำให้ pipeline แดงทันทีตั้งแต่วันแรก
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M08 · Programming for Testers](../modules/M08-programming-for-testers.md) — module, import
- [M17 · Flaky tests & debugging](../modules/M17-flaky-tests-debugging.md) — failed กับ error ในการวิเคราะห์ปัญหา

## อ้างอิง

- REF-150 — pytest docs: exit codes (5 = no tests were collected)
- REF-152 — pytest docs: conventions for test discovery (`test_*.py`, `test` prefix)
- REF-156 — JUnit XML format reference (testmoapp/junitxml): failure vs error
- REF-157 — pytest docs: managing output (`f` failed, `E` error; example `ERROR at setup`)
- REF-159 — Python docs: `importlib` — "Importing a source file directly"

---

[← 02 · Assertions & exit codes](02-assertions.md) · [04 · Fixtures →](04-fixtures.md)

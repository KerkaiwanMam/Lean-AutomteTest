# 10 · Reports for CI

> ผลการรันที่เครื่องอ่านได้ (JUnit XML) และหลักฐานที่คนอ่านได้ (screenshot ตอน test ล้ม)

**โมดูล:** 4 · The Framework · **เวลา:** ~60 นาที · **ต้องมี:** ShopLab (T1), chromedriver (T2) · **บทก่อนหน้า:** [09 · Page objects](09-page-objects.md) · **บทถัดไป:** [11 · Conclusion & capstone](11-conclusion.md)

## ภาพรวม

exit code (บท 02) บอก CI ได้แค่ "ผ่าน/ไม่ผ่าน" ทั้งชุด แต่ทีมอยากเห็นว่า **ตัวไหน** ล้ม ล้มบ่อยแค่ไหน ใช้เวลาเท่าไร และ UI test ที่ล้มเห็นอะไรบนจอตอนนั้น บทนี้เพิ่มรายงาน 2 แบบ: JUnit XML ที่ระบบ CI อ่านได้ และ screenshot อัตโนมัติเมื่อ UI test ล้ม

**วัตถุประสงค์:**

- เขียน JUnit XML ด้วย `xml.etree.ElementTree` ตามรูปแบบที่ CI ใช้กัน
- ส่งต่อ "สถานะของ test ปัจจุบัน" จาก runner ไปให้ fixture teardown
- เจอและแก้กับดัก `python -m` ที่ทำให้ module ถูกโหลด 2 ครั้ง

**จบบทนี้คุณจะมี:** `hardway/report.py`, ตัวเลือก `--junit`, และ fixture `driver` ที่ถ่าย screenshot เมื่อ test ล้ม

## JUnit XML คืออะไร

ชื่อมาจาก JUnit (Java) แต่กลายเป็นรูปแบบกลางที่ runner ภาษาอื่นเขียนออก และ CI อ่านเข้า — เช่น GitLab เก็บไฟล์ JUnit XML ผ่าน `artifacts:reports:junit` แล้วแสดงในหน้า merge request (REF-117) **ไม่มีสเปกทางการ** — เอกสารอ้างอิงที่ใช้กันกว้างขวางเขียนไว้ตรง ๆ ว่า "no official specification" (REF-156) เราจึงเขียนเฉพาะส่วนที่เป็นแกนกลาง:

```xml
<testsuite name="tests" tests="4" failures="1" errors="1" time="0.012">
  <testcase classname="test_mixed" name="test_pass_first" time="0.000" />
  <testcase classname="test_mixed" name="test_fails" time="0.000">
    <failure message="one is not two">one is not two</failure>
  </testcase>
  <testcase classname="test_mixed" name="test_errors" time="0.000">
    <error message="ZeroDivisionError: division by zero">ZeroDivisionError: division by zero</error>
  </testcase>
  ...
</testsuite>
```

- `<failure>` = assertion/check ไม่ผ่าน · `<error>` = เกิด error ที่ไม่คาดคิด (REF-156) — ตรงกับ failed/error ที่ runner แยกไว้ตั้งแต่บท 03
- testcase ที่ไม่มี element ลูกถือว่าผ่าน (REF-156)

## ขั้นที่ 1 · `hardway/report.py`

```python
"""JUnit XML, the report format CI servers read."""
import xml.etree.ElementTree as ET


def write_junit(results, path, suite_name="hardway", elapsed=0.0):
    suite = ET.Element("testsuite", {
        "name": suite_name,
        "tests": str(len(results)),
        "failures": str(sum(r["outcome"] == "failed" for r in results)),
        "errors": str(sum(r["outcome"] == "error" for r in results)),
        "time": f"{elapsed:.3f}",
    })
    for r in results:
        file_part, _, name = r["id"].partition("::")
        case = ET.SubElement(suite, "testcase", {
            "classname": file_part.removesuffix(".py"),
            "name": name or file_part,
            "time": f"{r['time']:.3f}",
        })
        if r["outcome"] == "failed":
            ET.SubElement(case, "failure", {"message": r["message"]}).text = r["message"]
        elif r["outcome"] == "error":
            ET.SubElement(case, "error", {"message": r["message"]}).text = r["message"]
    ET.ElementTree(suite).write(path, encoding="utf-8", xml_declaration=True)
```

ใช้ `ElementTree` แทนการต่อ string เอง เพราะข้อความ error มักมี `<`, `>`, `&`, `"` (เช่น `expected '<b>'`) — `ElementTree` escape ให้ ส่วน f-string จะได้ XML พัง

ผลลัพธ์ของ runner เก็บเป็น dict มีเวลาต่อ test มาตั้งแต่บท 03 — ตอนนี้ได้ใช้แล้ว

## ขั้นที่ 2 · `--junit` ใน runner

แก้ `hardway/runner.py`:

```python
def run(target, keyword=None, junit=None, out=sys.stdout):
    ...
    print(f"== {counts['passed']} passed, ...", file=out)       # บรรทัดสรุปเดิม
    if junit:
        from hardway.report import write_junit
        write_junit(results, junit, suite_name=pathlib.Path(target).name, elapsed=elapsed)
    if not results:
        return 5
    ...


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m hardway.runner")
    parser.add_argument("target", help="a folder of test_*.py files, or one file")
    parser.add_argument("-k", dest="keyword", help="run only tests whose id contains this text")
    parser.add_argument("--junit", help="write a JUnit XML report to this path")
    args = parser.parse_args(argv)
    return run(args.target, args.keyword, args.junit)
```

```powershell
python -m hardway.runner tests --junit report.xml
```

> ✅ **Check:** `--junit writes a JUnit XML report CI can read`

## ขั้นที่ 3 · screenshot เมื่อ test ล้ม: ใครรู้ว่าล้ม?

fixture `driver` มี browser อยู่ในมือ แต่ไม่รู้ว่า test ผ่านหรือล้ม — runner รู้ เราจึงให้ runner ประกาศสถานะไว้ในที่ที่ fixture อ่านได้ ก่อนเรียก teardown

ใน `hardway/runner.py` ใต้ import:

```python
# The test that is running now. Fixture teardowns read CURRENT["failed"] (screenshot on failure).
CURRENT = {"id": None, "failed": False}
```

ใน `run_one` — ตั้ง id ตอนเริ่ม และตั้ง `failed` **ก่อน** `manager.finish(teardowns)`:

```python
def run_one(test_id, func, manager):
    CURRENT.update(id=test_id, failed=False)
    ...
    except Exception as exc:  # any other exception is an error, not a failure
        outcome, message = "error", f"{type(exc).__name__}: {exc}"
    CURRENT["failed"] = outcome != "passed"
    try:
        manager.finish(teardowns)
    ...
```

แล้วแก้ `driver` ใน `tests/fixtures.py` ให้เป็น yield fixture (เพิ่ม `import pathlib`, `import re`, `from hardway.runner import CURRENT` ที่หัวไฟล์):

```python
@fixture
def driver(browser):
    """The session browser with no cookies left from the last test, plus a screenshot
    in artifacts/ when the test fails."""
    browser.clear_cookies()
    yield browser
    if CURRENT["failed"]:
        pathlib.Path("artifacts").mkdir(exist_ok=True)
        name = re.sub(r"[^\w.-]", "_", CURRENT["id"].split("::")[-1])
        browser.screenshot(f"artifacts/{name}.png")
```

ทดสอบด้วย test ที่ล้มโดยตั้งใจ (ใส่ไฟล์ชั่วคราวใน `tests/` แล้วลบทิ้ง):

```python
def test_probe(driver, base_url):
    driver.get(base_url + "/login")
    assert False, "fails on purpose"
```

```powershell
python -m hardway.runner tests -k probe
ls artifacts
```

> ⚠️ test ล้มตามที่ตั้งใจ — แต่ **ไม่มีโฟลเดอร์ `artifacts`**

```
FAILED test_zz_probe.py::test_probe
       fails on purpose
== 0 passed, 1 failed, 0 errors in 1.44s ==
ls: cannot access 'artifacts': No such file or directory
```

โค้ดดูถูกทุกบรรทัด แล้วทำไม `CURRENT["failed"]` ใน fixture ยังเป็น `False`?

## ขั้นที่ 4 · กับดัก `python -m`: module เดียว โหลด 2 ครั้ง

เอกสาร Python ระบุว่า `-m` หา module ด้วยกลไก import ปกติ แล้ว "execute its contents as the `__main__` module" (REF-147) ดังนั้นระหว่างการรันมี module 2 ตัวจากไฟล์เดียวกัน:

```
python -m hardway.runner tests
   │
   ├─ sys.modules["__main__"]        ← runner.py ที่กำลังรันอยู่  → CURRENT ก้อนที่ 1 (runner เขียนที่นี่)
   │
   └─ tests/fixtures.py: from hardway.runner import CURRENT
      sys.modules["hardway.runner"]  ← runner.py ถูกโหลดใหม่อีกรอบ → CURRENT ก้อนที่ 2 (fixture อ่านที่นี่)
```

runner ตั้ง `failed = True` ใน dict ก้อนที่ 1 แต่ fixture อ่านก้อนที่ 2 ซึ่งไม่มีใครแตะ — บั๊กชนิดนี้ไม่มี error ไม่มี warning มีแค่ "ไม่มีอะไรเกิดขึ้น" (เราเจอมันจริงตอนสร้างเฉลยของคอร์สนี้)

แก้ที่ท้าย `hardway/runner.py`:

```python
if __name__ == "__main__":
    # `python -m hardway.runner` runs this file as the module "__main__". A fixture that does
    # `from hardway.runner import CURRENT` imports it AGAIN as "hardway.runner": two modules, two
    # CURRENT dicts. Run main() from the imported module so everyone shares the same CURRENT.
    from hardway.runner import main as shared_main
    sys.exit(shared_main())
```

รันอีกครั้ง:

```
FAILED test_zz_probe.py::test_probe
       fails on purpose
== 0 passed, 1 failed, 0 errors in 3.33s ==
test_probe.png
```

เปิด `artifacts/test_probe.png` — เห็นหน้า login ตอนที่ test ล้ม แล้วลบไฟล์ probe ทิ้ง

> ✅ **Check:** `a failing UI test leaves a screenshot in artifacts/`

## ขั้นที่ 5 · ใช้ใน CI

ตัวอย่าง job ของ GitLab (เทียบกับ `.github/workflows/test.yml` ของคอร์สใน M18):

```yaml
ui-tests:
  script:
    - python -m hardway.runner tests --junit report.xml
  artifacts:
    when: always            # เก็บไฟล์แม้ job ล้ม — ตอนล้มคือตอนที่ต้องการที่สุด
    paths: [artifacts/]
    reports:
      junit: report.xml
```

> ⚠️ ตัวอย่างนี้ **ยังไม่ได้รันบน GitLab จริง** ในคอร์สนี้ — ใช้เป็นโครงเท่านั้น (ดูความหมายของ `artifacts:reports:junit` ที่ REF-117)

## เรื่องเดียวกันใน Playwright และ Robot

| ที่เราสร้าง | Playwright | Robot Framework |
|---|---|---|
| `--junit report.xml` (ElementTree) | reporter `junit` (REF-165) | option `--xunit` (REF-021) |
| screenshot เมื่อ test ล้ม (`CURRENT["failed"]`) | `screenshot: 'only-on-failure'` (REF-166) | `run_on_failure` ของ Browser library — ค่าตั้งต้นคือ `Take Screenshot` (REF-022) |
| บรรทัดสรุปใน console | reporter `list` + `html` | `output.xml`, `log.html`, `report.html` สร้างเสมอ (REF-021) |

`tests/playwright/playwright.config.ts` (ตอนรันใน CI):

```typescript
    ? [['list'], ['github'], ['html', { open: 'never' }], ['junit', { outputFile: 'test-results/junit.xml' }]]
  ...
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
```

`tests/robot/resources/browser.resource` และคำสั่งใน `.github/workflows/test.yml`:

```robotframework
Library             Browser    timeout=10s    auto_closing_level=SUITE    run_on_failure=Take Screenshot \ EMBED
```

```powershell
pabot --processes 4 --outputdir results --variable RESET_DATA:False ... --exclude legacy --xunit xunit.xml tests
```

**ความต่างที่ควรรู้:**

- ทั้งสามแบบส่ง **JUnit/xUnit XML** ให้ CI เหมือนกัน — นี่คือเหตุผลที่ CI ทุกเจ้าอ่านผลได้โดยไม่ต้องรู้ว่าใช้เครื่องมือไหน
- Playwright เก็บได้มากกว่า screenshot: `trace` และ `video` ตอน test ล้ม ส่วนของเราเก็บแค่ภาพเดียว

## สรุป

- exit code ให้คำตอบเดียว; JUnit XML ให้ผลรายตัว เวลา และข้อความ — CI อ่านได้
- JUnit XML ไม่มีสเปกทางการ เขียนเฉพาะแกนกลาง: `testsuite` (tests/failures/errors/time) → `testcase` → `failure`/`error`
- สร้าง XML ด้วย `ElementTree` ไม่ใช่ต่อ string
- runner ส่งสถานะ test ให้ teardown ผ่านสถานะกลาง (`CURRENT`) — ต้องตั้งก่อนเรียก teardown
- `python -m` รันไฟล์เป็น `__main__` — ถ้ามีคน import module เดียวกัน จะได้สถานะ 2 ชุด

## ทบทวน

1. ทำไมรายงาน JUnit XML แยก `<failure>` กับ `<error>` และทีมใช้ความต่างนี้อย่างไร?
2. ถ้าย้ายบรรทัด `CURRENT["failed"] = ...` ไปไว้ **หลัง** `manager.finish(teardowns)` จะเกิดอะไร?
3. อธิบายด้วยคำของคุณเองว่าทำไม `from hardway.runner import CURRENT` ใน fixture ได้ dict คนละก้อนกับที่ runner ใช้ ก่อนแก้ขั้นที่ 4

<details>
<summary>เฉลย</summary>

1. failure = ระบบตอบไม่ตรงที่คาด (สงสัยบั๊กของระบบ) · error = test/สภาพแวดล้อมพัง (ดู environment, ข้อมูล, ตัว test ก่อน) — แยกกันทำให้ triage ถูกคน
2. teardown จะเห็นค่าเริ่มต้น `False` เสมอ → ไม่มี screenshot เลยแม้ test ล้ม
3. `-m` รัน `runner.py` เป็น module ชื่อ `__main__`; เมื่อ fixture import `hardway.runner` Python ไม่พบชื่อนี้ใน `sys.modules` จึงโหลดไฟล์เดิมอีกครั้งเป็น module ใหม่ ที่มีตัวแปรระดับ module ของตัวเอง
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M18 · CI/CD & reporting](../modules/M18-ci-cd-reporting.md) — job graph, artifact, reporter
- [M17 · Flaky tests & debugging](../modules/M17-flaky-tests-debugging.md) — ใช้ screenshot/trace สืบหาสาเหตุ

## อ้างอิง

- REF-156 — JUnit XML format reference (testmoapp/junitxml)
- REF-117 — GitLab Docs: `artifacts:reports:junit`
- REF-147 — Python docs: command line `-m`

---

[← 09 · Page objects](09-page-objects.md) · [11 · Conclusion & capstone →](11-conclusion.md)

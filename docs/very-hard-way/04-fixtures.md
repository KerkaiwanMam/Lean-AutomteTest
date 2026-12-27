# 04 · Fixtures

> setup และ teardown ที่ test "ขอ" ด้วยชื่อ parameter — และ teardown ที่ทำงานแม้ test จะล้ม

**โมดูล:** 2 · The Engine · **เวลา:** ~75 นาที · **ต้องมี:** ShopLab (T1) · **บทก่อนหน้า:** [03 · The test runner](03-runner.md) · **บทถัดไป:** [05 · HTTP client & API tests](05-http-client.md)

## ภาพรวม

test เกือบทุกตัวต้องเตรียมของก่อนรัน (สร้าง user, login, เปิด browser) และเก็บกวาดหลังรัน (ลบข้อมูล, ปิด browser) ถ้าเขียนสิ่งเหล่านี้ในตัว test เอง จะเจอ 2 ปัญหา: โค้ดซ้ำทุก test และ **การเก็บกวาดไม่ทำงานเมื่อ test ล้ม** บทนี้สร้างระบบ fixture แบบเดียวกับแนวคิดของ pytest: test ประกาศสิ่งที่ต้องการเป็นชื่อ parameter, fixture ใช้ `yield` แบ่ง setup กับ teardown (REF-151)

**วัตถุประสงค์:**

- เห็นด้วยตาว่า cleanup ในตัว test หายไปเมื่อ test ล้ม
- ใช้ generator (`yield`) เป็นกลไก setup/teardown
- inject ค่าให้ test ตามชื่อ parameter ด้วย `inspect.signature`
- แยก scope `test` (สร้างใหม่ทุก test) กับ `session` (สร้างครั้งเดียว)
- teardown ทำงานย้อนลำดับ และครบทุกตัวแม้ตัวหนึ่งพัง

**จบบทนี้คุณจะมี:** `hardway/fixtures.py`, runner ที่รู้จัก fixture และ `tests/fixtures.py` ที่มี `base_url`

## ขั้นที่ 1 · ปัญหา: cleanup ที่ไม่เคยได้ทำงาน

สร้าง `demo/test_cleanup.py`:

```python
import json
import urllib.request

BASE = "http://localhost:3000"


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def test_without_fixture():
    user = post("/api/test/users", {})
    print("created", user["username"])
    assert user["role"] == "admin", "a fresh user is a customer"   # fails on purpose
    print("cleanup for", user["username"])                         # never runs
```

```powershell
python -m hardway.runner demo
```

> ⚠️ test นี้ตั้งใจให้ล้ม — ดูว่าบรรทัดไหน **ไม่** ถูกพิมพ์

```
created user_e06994ef
FAILED test_cleanup.py::test_without_fixture
       a fresh user is a customer
== 0 passed, 1 failed, 0 errors in 0.41s ==
```

ไม่มี `cleanup for ...` — `assert` โยน exception แล้วโค้ดที่เหลือของ function ถูกข้ามทั้งหมด ใน ShopLab แค่มี user ขยะเพิ่ม 1 คน แต่ในงานจริงอาจเป็นคำสั่งซื้อค้าง, ไฟล์ค้าง หรือ browser 50 ตัวที่ไม่เคยถูกปิด (ลบไฟล์ demo นี้เมื่อดูเสร็จ)

`try/finally` ในทุก test แก้ได้ แต่ซ้ำและลืมง่าย เราอยากให้ **runner** รับผิดชอบเรื่องนี้แทน

## ขั้นที่ 2 · `yield` คือรอยต่อระหว่าง setup กับ teardown

generator function หยุดที่ `yield` แล้วทำต่อเมื่อถูกเรียก `next()` อีกครั้ง — runner จึงทำแบบนี้ได้:

```
gen = user()              # ยังไม่ทำอะไร
value = next(gen)         # รัน setup จนถึง yield → ได้ค่าให้ test
test(user=value)          # จะผ่าน ล้ม หรือพัง ก็ได้
next(gen)                 # รัน teardown ต่อจาก yield → StopIteration = จบ
```

ขั้นสุดท้ายอยู่นอก `try` ของ test จึงรันเสมอ

## ขั้นที่ 3 · `hardway/fixtures.py`

```python
"""Fixtures: setup/teardown that tests ask for by parameter name."""
import inspect

REGISTRY = {}


def fixture(func=None, *, scope="test"):
    """Register a fixture. Use `yield` to split setup (before) from teardown (after)."""
    if scope not in ("test", "session"):
        raise ValueError("scope must be 'test' or 'session'")

    def register(f):
        REGISTRY[f.__name__] = (f, scope)
        return f

    return register(func) if func else register
```

`fixture` ใช้ได้ทั้ง `@fixture` และ `@fixture(scope="session")` — บรรทัดสุดท้ายแยกสองกรณีนี้: ถ้าถูกเรียกพร้อม function (`func` ไม่ใช่ `None`) ก็ลงทะเบียนเลย ถ้าไม่ ก็คืน decorator ไปรอ

ต่อด้วยตัวจัดการ:

```python
class FixtureManager:
    """Builds the values a test asks for and tears them down in reverse order."""

    def __init__(self):
        self.session_values = {}
        self.session_teardowns = []

    def _create(self, name, test_values, test_teardowns, chain=()):
        if name in chain:
            raise RuntimeError(f"fixture cycle: {' -> '.join(chain + (name,))}")
        if name not in REGISTRY:
            raise LookupError(f"fixture {name!r} not found")
        func, scope = REGISTRY[name]
        cache = self.session_values if scope == "session" else test_values
        if name in cache:
            return cache[name]
        deps = {p: self._create(p, test_values, test_teardowns, chain + (name,))
                for p in inspect.signature(func).parameters}
        result = func(**deps)
        if inspect.isgenerator(result):
            gen, result = result, next(result)
            (self.session_teardowns if scope == "session" else test_teardowns).append(gen)
        cache[name] = result
        return result

    def args_for(self, test_func):
        """Return (kwargs, teardowns) for one test."""
        values, teardowns = {}, []
        kwargs = {}
        try:
            for p in inspect.signature(test_func).parameters:
                kwargs[p] = self._create(p, values, teardowns)
        except BaseException:
            self.finish(teardowns)
            raise
        return kwargs, teardowns

    @staticmethod
    def finish(teardowns):
        """Run teardowns newest-first; every one runs even if an earlier one fails."""
        errors = []
        for gen in reversed(teardowns):
            try:
                next(gen)
            except StopIteration:
                pass
            except Exception as exc:  # report, keep tearing down
                errors.append(exc)
        teardowns.clear()
        if errors:
            raise errors[0]

    def close_session(self):
        self.finish(self.session_teardowns)
```

อ่านทีละเรื่อง:

| โค้ด | ทำไม |
|---|---|
| `inspect.signature(func).parameters` | ชื่อ parameter ของ function ตามลำดับ (REF-160) — ทั้ง test และ fixture ขอ fixture อื่นได้ด้วยวิธีเดียวกัน |
| `cache` แยก session/test | session fixture สร้างครั้งเดียวทั้งการรัน; test fixture สร้างใหม่ทุก test แต่ถ้า 2 fixture ใน test เดียวขอตัวเดียวกัน ได้ object เดียวกัน |
| `chain` | กัน fixture ที่ขอกันเป็นวง (a ขอ b, b ขอ a) ไม่ให้ recursion ไม่รู้จบ |
| `inspect.isgenerator(result)` | fixture ที่ใช้ `return` ธรรมดาก็ได้ (ไม่มี teardown) |
| `reversed(teardowns)` | สร้าง A แล้ว B ที่ใช้ A → ต้องปิด B ก่อน A |
| `args_for` จับ `BaseException` | ถ้า fixture ตัวที่ 3 พังตอน setup ตัวที่ 1–2 ที่สร้างไปแล้วต้องได้ teardown ด้วย |

## ขั้นที่ 4 · ให้ runner ใช้ fixture

แก้ `hardway/runner.py` 3 จุด

**(1) import** ต่อจาก `import traceback`:

```python
from hardway.fixtures import REGISTRY, FixtureManager
```

**(2) `run_one`** รับ `manager` ขอ kwargs ก่อนเรียก test แล้ว teardown นอก `try` ของ test:

```python
def run_one(test_id, func, manager):
    started = time.perf_counter()
    outcome, message = "passed", ""
    teardowns = []
    try:
        kwargs, teardowns = manager.args_for(func)
        func(**kwargs)
    except AssertionError as exc:
        outcome, message = "failed", str(exc) or "assertion failed"
    except Exception as exc:  # any other exception is an error, not a failure
        outcome, message = "error", f"{type(exc).__name__}: {exc}"
    try:
        manager.finish(teardowns)
    except Exception as exc:
        if outcome == "passed":
            outcome, message = "error", f"teardown: {type(exc).__name__}: {exc}"
    return {"id": test_id, "outcome": outcome, "message": message,
            "time": time.perf_counter() - started}
```

fixture ที่ไม่มีอยู่จะโยน `LookupError` จาก `args_for` → นับเป็น **error** ของ test นั้นตัวเดียว

**(3) `run`** โหลด `fixtures.py` ในโฟลเดอร์เดียวกับ test ก่อน (คล้าย `conftest.py` ของ pytest), สร้าง manager, และปิด session ตอนจบ:

```python
    folder, files = collect(target)
    REGISTRY.clear()
    results = []
    fixtures_file = folder / "fixtures.py"
    if fixtures_file.exists():
        try:
            load_module(fixtures_file)
        except Exception:
            results.append({"id": "fixtures.py", "outcome": "error",
                            "message": traceback.format_exc().strip().splitlines()[-1], "time": 0.0})
    manager = FixtureManager()
    for path in files:
        ...                                                   # เหมือนเดิม
            results.append(run_one(test_id, func, manager))   # ส่ง manager
    try:
        manager.close_session()
    except Exception as exc:
        results.append({"id": "<session teardown>", "outcome": "error", "message": str(exc), "time": 0.0})
```

> 💡 `fixtures.py` ไม่ขึ้นต้นด้วย `test_` runner จึงไม่เก็บ function ในนั้นเป็น test

## ขั้นที่ 5 · ดูลำดับการทำงานด้วยตา

`demo/fixtures.py`:

```python
from hardway.fixtures import fixture


@fixture(scope="session")
def config():
    print("  setup    config   (session)")
    yield {"currency": "THB"}
    print("  teardown config   (session)")


@fixture
def user(config):
    print("  setup    user")
    yield {"name": "tester", "currency": config["currency"]}
    print("  teardown user")
```

`demo/test_fixtures_demo.py`:

```python
def test_first(user):
    print("  run      test_first")
    assert user["currency"] == "THB"


def test_second(user):
    print("  run      test_second")
    assert user["name"] == "someone else", "fails on purpose"
```

```
  setup    config   (session)
  setup    user
  run      test_first
  teardown user
  setup    user
  run      test_second
  teardown user
  teardown config   (session)
PASSED test_fixtures_demo.py::test_first
FAILED test_fixtures_demo.py::test_second
       fails on purpose
== 1 passed, 1 failed, 0 errors in 0.01s ==
```

สังเกต: `config` setup ครั้งเดียว, `user` setup 2 ครั้ง, และ **`teardown user` ทำงานหลัง `test_second` ที่ล้ม**

> ✅ **Check:** `fixture values are injected by parameter name`
>
> ✅ **Check:** `test fixtures run per test, session fixtures once`
>
> ✅ **Check:** `teardown runs after every test, even a failing one, in the right order`
>
> ✅ **Check:** `an unknown fixture is an error for that test only`

<details>
<summary>💡 Hint: check ลำดับ teardown ล้ม</summary>

checker คาดลำดับ `config-setup, user-setup, test_a, user-teardown, user-setup, test_b, user-teardown, test_c, config-teardown` — ถ้า `config-teardown` มาก่อน `test_c` แปลว่าปิด session fixture ทุกครั้งหลัง test (ผิด scope); ถ้าไม่มี `user-teardown` หลัง `test_b` แปลว่า teardown ยังอยู่ใน `try` เดียวกับ test
</details>

## ขั้นที่ 6 · fixture แรกของชุด test จริง

สร้าง `tests/fixtures.py`:

```python
"""Shared fixtures, loaded by hardway.runner before any test file."""
import os

from hardway.fixtures import fixture


@fixture(scope="session")
def base_url():
    return os.environ.get("BASE_URL", "http://localhost:3000")
```

ไฟล์นี้จะโตขึ้นทุกบท: `api`, `customer` (บท 05), `browser`, `driver` (บท 07), screenshot เมื่อ fail (บท 10)

> ✅ **Check:** `tests/fixtures.py provides base_url`

## เรื่องเดียวกันใน Playwright และ Robot

| ที่เราสร้าง | Playwright | Robot Framework |
|---|---|---|
| `@fixture` + `yield` (setup ก่อน, teardown หลัง) | fixture + `await use(...)` — setup ก่อน `use`, teardown หลัง `use` (REF-162) | `Suite Setup`, `Test Setup`, `Test Teardown` — teardown รันเสมอแม้ test ล้ม (REF-021) |
| ฉีด fixture ตามชื่อ parameter | ขอ fixture ด้วยชื่อใน argument ของ test เหมือนกันทุกอย่าง (REF-162) | ไม่มีการฉีดตามชื่อ — เรียก keyword แล้วเก็บค่าที่คืนมาในตัวแปร |
| `customer` (สร้าง user ใหม่ทุก test) | fixture `freshUser` | keyword `Create Test User` |

fixture ของโปรเจกต์ — `tests/playwright/src/fixtures/test.ts`:

```typescript
  newApi: async ({ playwright }, use) => {
    const contexts: APIRequestContext[] = [];
    await use(async () => {
      const ctx = await playwright.request.newContext({ baseURL: env.baseURL });
      contexts.push(ctx);
      return new ShopLabApi(ctx);
    });
    await Promise.all(contexts.map((c) => c.dispose()));
  },

  freshUser: async ({ api }, use) => use(await api.createUser()),
```

บรรทัดหลัง `await use(...)` คือ teardown — ตรงกับโค้ดหลัง `yield` ของเรา และ `newApi` เป็น **factory fixture** แบบเดียวกับ `cod_order` (บท 06) ส่วน test ขอ fixture ด้วยชื่อ: `async ({ page, loginPage, freshUser }) => ...`

Robot — `tests/robot/tests/ui/01_login.robot`:

```robotframework
Suite Setup         Open ShopLab Browser
Test Setup          New ShopLab Page    /login
...
Valid Customer Can Log In And Out
    ${user}=    Create Test User
```

**ความต่างที่ควรรู้:** `scope="session"` ของเรา ≈ `Suite Setup` ของ Robot (ทำครั้งเดียวต่อ suite) ส่วน fixture ทุกตัวใน `test.ts` ของโปรเจกต์นี้สร้างใหม่ทุก test

## สรุป

- cleanup ที่เขียนในตัว test **ไม่ทำงานเมื่อ test ล้ม** — ต้องให้ runner เป็นคนเรียก
- `yield` แบ่ง setup/teardown; runner เรียก `next()` ครั้งที่สองนอก `try` ของ test
- test ขอ fixture ด้วยชื่อ parameter; fixture ขอ fixture อื่นได้แบบเดียวกัน
- scope `test` = สร้างใหม่ทุก test (แยกข้อมูลกัน); `session` = ครั้งเดียว (ของแพง เช่น browser)
- teardown ย้อนลำดับ และทำครบทุกตัวแม้ตัวหนึ่งพัง

## ทบทวน

1. ถ้า fixture `browser` เป็น scope `test` แทน `session` ชุด test UI 50 ตัวจะต่างไปอย่างไร? มีข้อดีอะไรบ้าง?
2. fixture `order` ขอ `customer` ซึ่งขอ `api` — teardown ควรทำในลำดับใด เพราะอะไร?
3. ทำไม runner ของเราให้ fixture ที่ไม่มีอยู่เป็น error ของ test ตัวนั้น แทนที่จะหยุดทั้งการรัน?

<details>
<summary>เฉลย</summary>

1. เปิด/ปิด browser 50 ครั้ง ช้าลงมาก แต่แยกกันสมบูรณ์ (cookie, localStorage, หน้าเว็บที่ค้าง) — บท 07 เราเลือก session scope แล้วล้าง cookie ใน fixture `driver` ระดับ test เพื่อได้ทั้งความเร็วและการแยกข้อมูล
2. `order` → `customer` → `api` (ย้อนลำดับการสร้าง) เพราะ order อ้างถึง customer; ถ้าลบ customer ก่อน การยกเลิก order อาจทำไม่ได้
3. เพื่อให้ test ที่เหลือยังให้ข้อมูลได้ — ชื่อ fixture ผิด 1 จุดไม่ควรซ่อนผลของ test อีก 99 ตัว (หลักเดียวกับไฟล์ import ไม่ได้ในบท 03)
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M15 · Framework architecture](../modules/M15-framework-architecture.md) — fixture ใน Playwright (`test.extend`)
- [M16 · Test data & environments](../modules/M16-test-data-environments.md) — การสร้างและเก็บกวาด test data

## อ้างอิง

- REF-151 — pytest docs: fixtures (ขอด้วยชื่อ argument, teardown หลัง `yield`, scope `session`)
- REF-160 — Python docs: `inspect` (`signature().parameters`, `isgenerator`)

---

[← 03 · The test runner](03-runner.md) · [05 · HTTP client & API tests →](05-http-client.md)

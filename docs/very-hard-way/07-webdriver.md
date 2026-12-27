# 07 · WebDriver by hand

> คุยกับ Chrome ผ่าน W3C WebDriver — ไม่มี Selenium มีแค่ HTTP + JSON

**โมดูล:** 3 · The Drivers · **เวลา:** ~90 นาที · **ต้องมี:** ShopLab (T1), chromedriver (T2) · **บทก่อนหน้า:** [06 · Database checks](06-database.md) · **บทถัดไป:** [08 · Waiting](08-waiting.md)

## ภาพรวม

Selenium, WebdriverIO, Robot SeleniumLibrary ดูเหมือนคนละเครื่องมือ แต่ทั้งหมดส่งคำสั่งแบบเดียวกันไปที่ driver ของ browser: **HTTP request ที่มี JSON** ตามมาตรฐาน W3C WebDriver (มาตรฐานนี้พัฒนามาจาก Selenium WebDriver — REF-080) บทนี้เราจะส่ง request พวกนั้นเอง ทีละตัว จนได้ class `Browser` ที่ login ShopLab ได้

**วัตถุประสงค์:**

- อธิบายเส้นทาง test → chromedriver → Chrome → หน้าเว็บ
- ใช้ endpoint หลักของ WebDriver: session, navigate, find element, click, send keys, text, screenshot
- แปลง error ของ protocol เป็น exception ที่อ่านรู้เรื่อง
- เห็นด้วยตาว่า "เร็วเกินไป" คือปัญหาอันดับหนึ่งของ UI test

**จบบทนี้คุณจะมี:** `hardway/webdriver.py`, fixture `browser` + `driver`, `tests/test_ui_login.py`

## สามชั้นของ UI automation

```
 test (Python)                chromedriver :9515                 Chrome
 ─────────────                ──────────────────                 ──────
 Browser.click(css) ──HTTP──► POST /session/{id}/element ───────► หา element ใน DOM
                    ◄─JSON─── {"value": {"element-6066-…": "f.FE6…"}}
                    ──HTTP──► POST /session/{id}/element/{eid}/click ──► คลิกจริง
                    ◄─JSON─── {"value": null}
```

- **test ของเรา** ไม่รู้จัก Chrome เลย รู้แค่ HTTP
- **chromedriver** แปลคำสั่ง WebDriver เป็นคำสั่งภายในของ Chrome — Firefox ใช้ geckodriver, Safari ใช้ safaridriver ด้วย protocol เดียวกัน
- เพราะเป็นมาตรฐาน โค้ดของเราใช้กับ driver ตัวอื่นได้แทบไม่ต้องแก้ (ต่างกันที่ `goog:chromeOptions` ซึ่งเป็น option เฉพาะ Chrome)

## ขั้นที่ 1 · เปิด chromedriver

T2 (ดูวิธีหาไฟล์ใน [01 · Tips](01-tips.md) §5):

```powershell
chromedriver --port=9515
```

ตรวจที่ <http://localhost:9515/status> — ต้องเห็น `"ready": true` และรุ่นของ driver

> ✅ **Check:** `chromedriver is ready at DRIVER_URL`

## ขั้นที่ 2 · คุยกับ driver ด้วยมือ

ก่อนเขียน class ลองส่งคำสั่งเองใน REPL (T3) เพื่อเห็น protocol ดิบ:

```python
import json, urllib.request, urllib.error

def wd(method, path, body=None):
    req = urllib.request.Request("http://localhost:9515" + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())
```

**สร้าง session** — Chrome จะเปิดขึ้นมา (ไม่ใส่ `--headless=new` เพื่อให้เห็นกับตา):

```python
>>> st, body = wd("POST", "/session", {"capabilities": {"alwaysMatch": {"browserName": "chrome"}}})
>>> sid = body["value"]["sessionId"]
>>> st, sid, body["value"]["capabilities"]["browserVersion"]
(200, '4071d22565faf98ba2bf732363489686', '159.0.8154.109')
```

**ไปที่หน้า login แล้วถามว่าอยู่ที่ไหน:**

```python
>>> wd("POST", f"/session/{sid}/url", {"url": "http://localhost:3000/login"})
(200, {'value': None})
>>> wd("GET", f"/session/{sid}/url")
(200, {'value': 'http://localhost:3000/login'})
```

**หา element แล้วพิมพ์:**

```python
>>> st, b = wd("POST", f"/session/{sid}/element", {"using": "css selector", "value": '[data-testid="username"]'})
>>> b
{'value': {'element-6066-11e4-a52e-4f735466cecf': 'f.FE60F266BF69DE75AB49C8ECAF5AC11F.d.339585C0812646DAAAF9C955F173055F.e.3'}}
>>> el = b["value"]["element-6066-11e4-a52e-4f735466cecf"]
>>> wd("POST", f"/session/{sid}/element/{el}/value", {"text": "customer"})
(200, {'value': None})
```

ดูที่หน้าต่าง Chrome — ช่อง username มีคำว่า `customer` แล้ว

สังเกตรูปแบบ (REF-143):

- ทุกคำตอบห่อด้วย `{"value": ...}` — คำสั่งที่ไม่มีผลลัพธ์คืน `{"value": null}`
- element ถูกส่งกลับเป็น "reference" ใต้ key ตายตัว `element-6066-11e4-a52e-4f735466cecf` ที่มาตรฐานเรียกว่า *web element identifier* ไม่ใช่ตัว element จริง — ทุกคำสั่งต่อจากนั้นอ้าง element ผ่าน id นี้

**หา element ที่ไม่มี:**

```python
>>> st, b = wd("POST", f"/session/{sid}/element", {"using": "css selector", "value": "#no-such-thing"})
>>> st, b["value"]["error"]
(404, 'no such element')
```

error ของ WebDriver มาเป็น HTTP status (ที่นี่ 404) พร้อม JSON ที่มี `error`, `message`, `stacktrace` (REF-143) — นี่คือที่มาของ `NoSuchElementException` ที่ทุกคนเคยเจอใน Selenium

**ปิด session** (Chrome ปิดตาม):

```python
>>> wd("DELETE", f"/session/{sid}")
(200, {'value': None})
```

> ⚠️ ถ้าลืม `DELETE` หน้าต่าง Chrome จะค้างอยู่จน chromedriver ปิด — ใน CI แปลว่า process ค้างกินหน่วยความจำ นี่คือเหตุผลที่ `browser` ต้องเป็น fixture ที่มี teardown

## ขั้นที่ 3 · `hardway/webdriver.py`

ห่อสิ่งที่ทำด้วยมือเป็น class:

```python
"""Drive Chrome through the W3C WebDriver protocol: plain HTTP + JSON.

Start the driver yourself first:   chromedriver --port=9515
"""
import base64
import json
import urllib.error
import urllib.request

from hardway import DRIVER_URL

ELEMENT_KEY = "element-6066-11e4-a52e-4f735466cecf"  # fixed by the W3C spec ("web element identifier")


class WebDriverError(Exception):
    def __init__(self, error, message):
        first = message.splitlines()[0] if message else ""
        super().__init__(first if first.startswith(error) else f"{error}: {first}")  # chromedriver repeats it
        self.error = error


class Browser:
    def __init__(self, driver_url=DRIVER_URL, headless=True):
        self.driver_url = driver_url.rstrip("/")
        args = ["--window-size=1280,900"] + (["--headless=new"] if headless else [])
        caps = {"capabilities": {"alwaysMatch": {
            "browserName": "chrome", "goog:chromeOptions": {"args": args}}}}
        self.session_id = self._call("POST", "/session", caps)["sessionId"]

    def _call(self, method, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.driver_url + path, data=data, method=method,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read())["value"]
        except urllib.error.HTTPError as err:  # the spec sends errors as JSON with an HTTP error code
            value = json.loads(err.read())["value"]
            raise WebDriverError(value.get("error"), value.get("message", "")) from None

    def _s(self, path=""):
        return f"/session/{self.session_id}{path}"

    def get(self, url):
        self._call("POST", self._s("/url"), {"url": url})

    @property
    def url(self):
        return self._call("GET", self._s("/url"))

    def find_now(self, css):
        """One attempt, no waiting."""
        return self._call("POST", self._s("/element"), {"using": "css selector", "value": css})[ELEMENT_KEY]

    def find_all(self, css):
        found = self._call("POST", self._s("/elements"), {"using": "css selector", "value": css})
        return [e[ELEMENT_KEY] for e in found]

    def click(self, css):
        self._call("POST", self._s(f"/element/{self.find_now(css)}/click"), {})

    def type(self, css, text):
        el = self.find_now(css)
        self._call("POST", self._s(f"/element/{el}/clear"), {})
        self._call("POST", self._s(f"/element/{el}/value"), {"text": text})

    def text(self, css):
        return self._call("GET", self._s(f"/element/{self.find_now(css)}/text"))

    def texts(self, css):
        return [self._call("GET", self._s(f"/element/{el}/text")) for el in self.find_all(css)]

    def clear_cookies(self):
        self._call("DELETE", self._s("/cookie"))

    def screenshot(self, path):
        with open(path, "wb") as fh:
            fh.write(base64.b64decode(self._call("GET", self._s("/screenshot"))))

    def quit(self):
        try:
            self._call("DELETE", self._s())
        except (WebDriverError, urllib.error.URLError):
            pass
```

ข้อสังเกต:

- `_call` คือ `HttpClient` ของบท 05 ในรูปย่อ — แต่ **ต้องการ** ให้ error ระเบิด เพราะ "หา element ไม่เจอ" ไม่ใช่ผลที่ test ใช้ assert ต่อ
- method ของเรารับ **CSS selector** ไม่ใช่ element id → ทุกครั้งที่เรียก `click`/`text` จะหา element ใหม่ (สำคัญมากในบท 08)
- screenshot มาเป็น base64 PNG ใน `value`
- ทั้ง endpoint ที่ใช้อยู่ในตาราง Endpoints ของมาตรฐาน: New Session, Navigate To, Get Current URL, Find Element(s), Element Click, Element Clear, Element Send Keys, Get Element Text, Delete All Cookies, Take Screenshot, Delete Session (REF-143)

> ✅ **Check:** `Browser() opens a session and navigates`
>
> ✅ **Check:** `a missing element raises WebDriverError('no such element')`
>
> ✅ **Check:** `type, click and screenshot work (login flow)`

## ขั้นที่ 4 · fixture `browser` และ `driver`

เพิ่มใน `tests/fixtures.py` (และ `from hardway.webdriver import Browser` ที่หัวไฟล์):

```python
@fixture(scope="session")
def browser():
    b = Browser(headless=os.environ.get("HEADED") != "1")
    yield b
    b.quit()


@fixture
def driver(browser):
    """The session browser, with no cookies left over from the previous test."""
    browser.clear_cookies()
    return browser
```

- `browser` scope session: เปิด Chrome ครั้งเดียวทั้งการรัน (เปิดใหม่ทุก test ช้าหลายวินาทีต่อตัว)
- `driver` scope test: ล้าง cookie ก่อนทุก test → login ของ test ก่อนหน้าไม่รั่วมา
- อยากดู browser ทำงาน: `$env:HEADED = "1"` ก่อนรัน

## ขั้นที่ 5 · UI test ตัวแรก — แบบไม่รอ

`tests/test_ui_login.py`:

```python
"""UI tests through our own WebDriver client — first version, no waiting."""
from hardway.asserts import expect_equal

USERNAME = '[data-testid="username"]'
PASSWORD = '[data-testid="password"]'
SUBMIT = '[data-testid="login-button"]'
ERROR = '[data-testid="login-error"]'


def login(driver, base_url, username, password):
    driver.get(base_url + "/login")
    driver.type(USERNAME, username)
    driver.type(PASSWORD, password)
    driver.click(SUBMIT)


def test_customer_lands_on_catalog_after_login(driver, base_url, customer):
    login(driver, base_url, customer.username, customer.password)
    expect_equal(driver.url, base_url + "/", "page after login")


def test_wrong_password_shows_generic_error(driver, base_url, customer):
    login(driver, base_url, customer.username, "wrong-password")
    expect_equal(driver.text(ERROR), "Invalid username or password", "login error text")
```

สังเกตว่าเราใช้ fixture `customer` จากบท 05 สร้าง user ผ่าน **API** แล้วทดสอบ login ผ่าน **UI** — เตรียมข้อมูลทางที่เร็ว ทดสอบทางที่ต้องการ

```powershell
python -m hardway.runner tests -k test_ui_login
```

> ⚠️ test ทั้งสองจะล้ม — ทุกครั้ง

```
FAILED test_ui_login.py::test_customer_lands_on_catalog_after_login
       page after login: expected 'http://localhost:3000/' but got 'http://localhost:3000/login'
FAILED test_ui_login.py::test_wrong_password_shows_generic_error
       login error text: expected 'Invalid username or password' but got ''
== 0 passed, 2 failed, 0 errors in 3.43s ==
```

ไม่มีบั๊กใน ShopLab และ selector ก็ถูก ปัญหาคือ **เวลา**: `click` คืนค่าทันทีที่ Chrome คลิกเสร็จ แต่หน้า login ยังต้องส่ง `fetch('/api/auth/login')` และรอคำตอบก่อนจะเปลี่ยนหน้าหรือแสดง error test ของเราอ่านหน้าเว็บ **ก่อน** ที่ request นั้นจะกลับมา

```
test:     click ─► อ่าน url ─► assert ✗
browser:  click ─► fetch /api/auth/login ······ (รอคำตอบ) ······ ► เปลี่ยนหน้า
```

## ขั้นที่ 6 · แก้แบบบ้าน ๆ: วนถามซ้ำ

แก้ `tests/test_ui_login.py` — เพิ่ม `import time` และ helper:

```python
def poll(read, tries=50):
    """Call read() every 0.1 s until it returns something truthy (at most ~5 s)."""
    for _ in range(tries):
        value = read()
        if value:
            return value
        time.sleep(0.1)
    return read()
```

แล้วใช้ใน 2 test:

```python
def test_customer_lands_on_catalog_after_login(driver, base_url, customer):
    login(driver, base_url, customer.username, customer.password)
    poll(lambda: "/login" not in driver.url)
    expect_equal(driver.url, base_url + "/", "page after login")


def test_wrong_password_shows_generic_error(driver, base_url, customer):
    login(driver, base_url, customer.username, "wrong-password")
    expect_equal(poll(lambda: driver.text(ERROR)), "Invalid username or password", "login error text")
```

> ✅ **Check:** `tests/test_ui_login.py passes (2+ tests)`

ผ่านแล้ว แต่ลองนึกภาพ test 200 ตัวที่ทุกตัวต้องจำว่า "ตรงนี้ต้อง poll" — และ `poll` ตัวนี้ยังมีปัญหา: ถ้า `read()` โยน `WebDriverError` (element ยังไม่เกิด) มันจะระเบิดทันทีแทนที่จะรอ, และเมื่อหมดเวลาก็ไม่บอกว่ารออะไรอยู่ บทถัดไปจะแก้ทั้งสองเรื่อง และย้ายการรอเข้าไปไว้ใน `Browser` เอง

## เรื่องเดียวกันใน Playwright และ Robot

| ที่เราสร้าง | Playwright | Robot Framework (Browser library) |
|---|---|---|
| `Browser` คุยกับ chromedriver `:9515` ผ่าน W3C WebDriver | เปิด browser เอง — `playwright.config.ts` ไม่มี chromedriver หรือ URL ของ driver เลย มีแค่ `devices['Desktop Chrome']` | Browser library "uses Playwright Node module" เพื่อคุม Chromium, Firefox, WebKit (REF-022) — คือ Playwright ข้างใน Robot |
| `browser` fixture (session) + `clear_cookies()` ทุก test | หนึ่ง browser context ใหม่ต่อ test (REF-100) | `New Browser` ครั้งเดียวต่อ suite + `New Context` ทุก test |
| `find("[data-testid=login-button]")` | `page.getByTestId('login-button')` | `data-testid=login-button` |

`tests/robot/resources/common.resource`:

```robotframework
Open ShopLab Browser
    [Documentation]    One browser per suite; each test gets a fresh context (cookies isolated).
    New Browser    chromium    headless=${HEADLESS}    channel=${BROWSER_CHANNEL}
    Set Browser Timeout    ${BROWSER_TIMEOUT}

New ShopLab Page
    [Arguments]    ${path}=/
    New Context    baseURL=${BASE_URL}    locale=en-US    tracing=retain-on-failure
    New Page    ${BASE_URL}${path}
```

**ความต่างที่ควรรู้:**

- `clear_cookies()` ของเราล้างแค่ cookie ส่วน **browser context** ใหม่ของ Playwright/Browser library คือโปรไฟล์สะอาดทั้งชุด (REF-100) — ทั้งเร็วกว่าเปิด browser ใหม่และแยกกันได้ดีกว่า
- ชุด Robot และชุด Playwright ของโปรเจกต์นี้จึงใช้ **เครื่องยนต์ตัวเดียวกัน** ต่างกันแค่วิธีเขียน test; ส่วน `webdriver.py` ของเราใช้ chromedriver ซึ่งเป็นอีกเส้นทางหนึ่ง (W3C WebDriver, REF-143)

## สรุป

- UI automation = test → (HTTP/JSON) → driver → browser; Selenium และเพื่อน ๆ คือ client ของ protocol นี้
- ทุกคำตอบอยู่ใน `{"value": ...}`; element คือ reference ใต้ key `element-6066-11e4-a52e-4f735466cecf`
- error มาเป็น HTTP status + `{"error": "no such element", ...}`
- เปิด browser ครั้งเดียว (session fixture) แต่ล้าง cookie ทุก test
- UI test ที่ไม่รอ **ล้มเสมอ** กับหน้าที่ต้องคุยกับ server — ไม่ใช่ flaky แต่ผิดแน่นอน

## ทบทวน

1. ทำไม test ที่เขียนด้วย Selenium Python กับ WebdriverIO (JavaScript) จึงควบคุม chromedriver ตัวเดียวกันได้?
2. `driver.click(SUBMIT)` คืนค่าแล้ว แปลว่า login สำเร็จแล้วหรือไม่? อธิบายด้วยแผนภาพเวลาในขั้นที่ 5
3. ทำไม `Browser.click` รับ CSS selector แทนการรับ element id ที่หาไว้ก่อน?

<details>
<summary>เฉลย</summary>

1. ทั้งคู่พูด protocol เดียวกัน (W3C WebDriver: HTTP + JSON) chromedriver ไม่สนว่า client เขียนด้วยภาษาอะไร
2. ไม่ใช่ — แปลว่า Chrome **คลิกเสร็จ** เท่านั้น หลังคลิกหน้าเว็บยังต้องส่ง request ไป server และรอคำตอบก่อนเปลี่ยนหน้า
3. เพื่อหา element ใหม่ทุกครั้ง — หน้าเว็บสมัยใหม่วาด DOM ใหม่บ่อย element id ที่เก็บไว้อาจชี้ไปที่ element ที่ถูกลบแล้ว (บท 08 เรียกว่า stale) ซึ่งเป็นแนวคิดเดียวกับ Locator ของ Playwright ที่หา element ใหม่ทุกครั้งที่ใช้ (REF-020)
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M05 · Automation strategy](../modules/M05-automation-strategy.md) — WebDriver ในภาพรวมของเครื่องมือ
- [M07 · Web fundamentals & locators](../modules/M07-web-fundamentals-locators.md) — CSS selector, `data-testid`
- Robot Workbook 3.5 (`docs/exercises/robot/workbook.md`) — Selenium กับ Browser library รอต่างกันอย่างไร

## อ้างอิง

- REF-143 — W3C WebDriver (Working Draft, 26 Nov 2026): Endpoints §6.5, Errors §6.6, Elements §12
- REF-080 — W3C WebDriver Level 1 (Recommendation 2018; derived from Selenium WebDriver)
- REF-020 — Playwright docs (Locators re-query the DOM at each use)

---

[← 06 · Database checks](06-database.md) · [08 · Waiting →](08-waiting.md)

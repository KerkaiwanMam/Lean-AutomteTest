# 09 · Page objects

> ย้าย selector ทุกตัวไปไว้ในที่เดียว ให้ test อ่านเหมือน user story

**โมดูล:** 4 · The Framework · **เวลา:** ~60 นาที · **ต้องมี:** ShopLab (T1), chromedriver (T2) · **บทก่อนหน้า:** [08 · Waiting](08-waiting.md) · **บทถัดไป:** [10 · Reports for CI](10-reporting.md)

## ภาพรวม

ตอนนี้ test UI ของเรามี CSS selector กระจายอยู่ในไฟล์ test ถ้า ShopLab เปลี่ยน `data-testid="login-button"` เป็นอย่างอื่น เราต้องไล่แก้ทุกไฟล์ที่ login Page Object แก้เรื่องนี้: object ที่ห่อหน้าเว็บ (หรือส่วนหนึ่งของหน้า) ด้วย API ตามภาษาของ application (REF-153) test คุยกับ "หน้า login" ไม่ได้คุยกับ `input[data-testid=...]`

**วัตถุประสงค์:**

- แยก **อะไร** (test: user ทำอะไร คาดหวังอะไร) ออกจาก **อย่างไร** (page: selector, การรอ)
- ออกแบบ method ที่คืน `self` เพื่อเขียนต่อกันได้ และ method ที่คืนข้อมูลให้ test ไป assert
- เข้าใจว่าทำไม page object ไม่ควรมี assertion
- เขียน test ค้นหาสินค้าที่จับ BUG-03

**จบบทนี้คุณจะมี:** `tests/pages/` (LoginPage, CatalogPage, LabPage) และ test UI 6 ตัวที่ไม่มี selector สักตัว

## ขั้นที่ 1 · ปัญหาวัดได้

รัน check ของบทนี้ก่อนเริ่ม:

```
Lesson 09 — Page objects
  [WAIT] tests/pages/ holds 2+ page objects
         expected at least 2 page objects in tests/pages/ (e.g. login_page.py, catalog_page.py)
  [WAIT] no selectors in tests/test_ui_*.py
         selectors belong in tests/pages/, not in test files: test_ui_lab.py:7, test_ui_lab.py:8, test_ui_lab.py:13, test_ui_lab.py:18, test_ui_lab.py:19, test_ui_login.py:5, test_ui_login.py:6, test_ui_login.py:7, test_ui_login.py:8
```

9 บรรทัดใน 2 ไฟล์ที่ผูกกับโครงสร้าง HTML — และนี่แค่ 5 test checker ตรวจหา `data-testid`, string ที่ขึ้นต้นด้วย `#` `.` `[` และการเรียก `find_now`/`find_all` ในไฟล์ `test_ui_*.py` (กฎเดียวกับที่ทีมจริงมักใส่ไว้ใน lint)

## ขั้นที่ 2 · ชั้นของความรับผิดชอบ

```
 test_ui_search.py     "ค้น keyboard กับ KEYBOARD ต้องได้ผลเหมือนกัน"   ← อะไร + assertion
        │ CatalogPage.open().search("keyboard").product_names()
        ▼
 pages/catalog_page.py  SEARCH = '[data-testid="search-input"]'        ← อย่างไร (selector, การรอ)
        │ driver.type / click / wait_for_url / texts
        ▼
 hardway/webdriver.py   POST /session/{id}/element ...                 ← protocol
```

กติกาที่ใช้ในคอร์สนี้:

1. selector อยู่ใน `pages/` เท่านั้น
2. method ที่เป็น **การกระทำ** คืน `self` (หรือ page ถัดไป) → เขียนต่อกันเป็นประโยคได้
3. method ที่เป็น **การอ่าน** คืนข้อมูลดิบ (`str`, `list`) → test เป็นคนตัดสิน
4. **ไม่มี assertion ใน page object** — Martin Fowler เขียนว่าเขาเลือกไม่ใส่ assertion ใน page object (และบอกว่าเป็นเรื่องความชอบที่มีคนเห็นต่าง) (REF-153) เหตุผลในคอร์สนี้: page เดียวกันใช้ทั้ง test ที่คาดว่าสำเร็จและที่คาดว่าล้ม ถ้า `login()` assert ว่าสำเร็จ test รหัสผิดจะใช้มันไม่ได้

## ขั้นที่ 3 · `tests/pages/login_page.py`

สร้างโฟลเดอร์ `tests/pages/` พร้อม `__init__.py` ว่าง แล้ว:

```python
"""Every selector of the login page lives here, nowhere else."""


class LoginPage:
    USERNAME = '[data-testid="username"]'
    PASSWORD = '[data-testid="password"]'
    SUBMIT = '[data-testid="login-button"]'
    ERROR = '[data-testid="login-error"]'

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(self.base_url + "/login")
        return self

    def login(self, username, password):
        self.driver.type(self.USERNAME, username)
        self.driver.type(self.PASSWORD, password)
        self.driver.click(self.SUBMIT)
        return self

    def error_text(self):
        self.driver.wait_until_text(self.ERROR)
        return self.driver.text(self.ERROR)
```

> 💡 `from pages.login_page import LoginPage` ใช้ได้เพราะ `load_module` ของ runner (บท 03) ใส่โฟลเดอร์ของไฟล์ test ไว้ใน `sys.path` — นี่คือเหตุผลของบรรทัดนั้นที่เราเขียนไว้ตั้งแต่ต้น

## ขั้นที่ 4 · `tests/pages/catalog_page.py`

```python
"""The catalog (home) page."""


class CatalogPage:
    SEARCH = '[data-testid="search-input"]'
    SEARCH_BUTTON = '[data-testid="search-button"]'
    SUMMARY = '[data-testid="result-summary"]'
    PRODUCT_NAME = '[data-testid="product-name"]'

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(self.base_url + "/")
        self.driver.wait_until_text(self.SUMMARY)
        return self

    def search(self, term):
        self.driver.type(self.SEARCH, term)
        self.driver.click(self.SEARCH_BUTTON)
        self.driver.wait_for_url("search=")
        self.driver.wait_until_text(self.SUMMARY)
        return self

    def product_names(self):
        return self.driver.texts(self.PRODUCT_NAME)
```

`search()` รอ 2 จังหวะ และลำดับสำคัญ — อ่านจาก `practice-app/public/js/catalog.js`: เมื่อกด Search หน้าเว็บ (1) เปลี่ยน URL ด้วย `history.pushState` และ **ล้างข้อความสรุปเป็นค่าว่างทันที** แล้ว (2) เรียก API และเขียนข้อความสรุปใหม่เมื่อได้คำตอบ

```
click Search ─► URL มี ?search= ─► summary = ""  ─► (รอ API) ─► summary = "Showing 1–1 of 1 products"
                └ รอข้อ 1 ─────────────────────────────────────── └ รอข้อ 2 → ผลการค้นหาพร้อมอ่าน
```

ถ้ารอแค่ "summary มีข้อความ" โดยไม่รอ URL ก่อน เราอาจอ่านข้อความสรุป **ของหน้าก่อนค้นหา** ซึ่งยังไม่ถูกล้าง — test ผ่านด้วยข้อมูลผิด **การรอที่ถูกต้องมาจากการอ่านว่าหน้าเว็บทำงานอย่างไร** ไม่ใช่การเดา

## ขั้นที่ 5 · `tests/pages/lab_page.py`

```python
"""The /lab page (card 2: dynamic loading)."""


class LabPage:
    DELAYED_BUTTON = "#delayed-enable"
    LATE_ELEMENT = "#appeared"
    START_LOADING = "#start-loading"
    LOADED_TEXT = "#loaded-text"

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(self.base_url + "/lab")
        return self

    def click_delayed_button(self):
        self.driver.click(self.DELAYED_BUTTON)  # disabled for 3 s; click() waits until it is enabled
        return self.driver.text(self.DELAYED_BUTTON)

    def late_element_text(self):
        return self.driver.text(self.LATE_ELEMENT)

    def load_content(self):
        self.driver.click(self.START_LOADING)
        self.driver.wait_for_text(self.LOADED_TEXT, "Hello World!")
        return self.driver.text(self.LOADED_TEXT)
```

> ✅ **Check:** `tests/pages/ holds 2+ page objects`

## ขั้นที่ 6 · เขียน test ใหม่ให้อ่านเหมือนเรื่องเล่า

`tests/test_ui_login.py`:

```python
"""UI tests through our own WebDriver client and page objects."""
from hardway.asserts import expect_equal
from hardway.wait import wait_until
from pages.login_page import LoginPage


def test_customer_lands_on_catalog_after_login(driver, base_url, customer):
    LoginPage(driver, base_url).open().login(customer.username, customer.password)
    # not wait_for_url(base_url + "/"): ".../login" contains that too, so it would pass at once
    wait_until(lambda: "/login" not in driver.url, driver.timeout, message="to leave the login page")
    expect_equal(driver.url, base_url + "/", "page after login")


def test_wrong_password_shows_generic_error(driver, base_url, customer):
    page = LoginPage(driver, base_url).open().login(customer.username, "wrong-password")
    expect_equal(page.error_text(), "Invalid username or password", "login error text")
```

`tests/test_ui_lab.py`:

```python
"""Dynamic pages: no time.sleep, only waiting for conditions."""
from hardway.asserts import expect_equal
from pages.lab_page import LabPage


def test_delayed_button_can_be_clicked(driver, base_url):
    expect_equal(LabPage(driver, base_url).open().click_delayed_button(), "Clicked!", "button text after click")


def test_element_that_appears_later(driver, base_url):
    expect_equal(LabPage(driver, base_url).open().late_element_text(), "I have appeared!", "text of the late element")


def test_dynamic_loading(driver, base_url):
    expect_equal(LabPage(driver, base_url).open().load_content(), "Hello World! Content loaded.", "loaded text")
```

และ test ใหม่ `tests/test_ui_search.py`:

```python
"""The test reads like the user story; selectors live in pages/."""
from hardway.asserts import expect_equal
from pages.catalog_page import CatalogPage


def test_search_ignores_case(driver, base_url):
    lower = CatalogPage(driver, base_url).open().search("keyboard").product_names()
    upper = CatalogPage(driver, base_url).open().search("KEYBOARD").product_names()
    expect_equal(upper, lower, "results for KEYBOARD vs keyboard")
    expect_equal(lower, ["Mechanical Keyboard"], "results for keyboard")
```

assertion ที่สองสำคัญ: ถ้าการค้นหาพังจนคืน `[]` ทั้งสองแบบ assertion แรกจะผ่าน (`[] == []`) — ต้องมีตัวยึดว่า "keyboard" ต้องเจอสินค้าจริง

> ✅ **Check:** `no selectors in tests/test_ui_*.py`
>
> ✅ **Check:** `tests/test_ui_*.py pass (6+ tests)`

## ขั้นที่ 7 · Bug Mode

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/config -ContentType application/json -Body '{"bugMode":true}'
python -m hardway.runner tests -k test_ui_
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/reset
```

```
FAILED test_ui_login.py::test_wrong_password_shows_generic_error
       login error text: expected 'Invalid username or password' but got 'Wrong password'
FAILED test_ui_search.py::test_search_ignores_case
       results for keyboard: expected ['Mechanical Keyboard'] but got []
```

BUG-13 ถูกจับซ้ำจากฝั่ง UI (บท 05 จับจาก API) และ BUG-03 — การค้นหาแยกตัวพิมพ์เล็ก/ใหญ่ — ถูกจับโดย assertion ตัวที่สองพอดี ตามที่ขั้นที่ 6 อธิบาย

> ✅ **Check:** `UI tests fail when ShopLab Bug Mode is ON`

## เรื่องเดียวกันใน Playwright และ Robot

| ที่เราสร้าง | Playwright | Robot Framework |
|---|---|---|
| `pages/login_page.py` class `LoginPage` | class `LoginPage` ใน `src/pages/LoginPage.ts` (Playwright มีหน้าเอกสารเรื่อง page object model, REF-167) | resource file `resources/pages/login_page.resource` — keyword + ตัวแปร selector (REF-021) |
| selector อยู่ใน page object ที่เดียว | `readonly` Locator ใน constructor | `*** Variables ***` ของ resource |

`tests/playwright/src/pages/LoginPage.ts` (ย่อ):

```typescript
    this.username = page.getByLabel('Username');
    this.password = page.getByLabel('Password', { exact: true });
    this.submit = page.getByTestId('login-button');
    this.error = page.getByTestId('login-error');
  ...
  async login({ username, password }: Credentials): Promise<void> {
    await this.username.fill(username);
    await this.password.fill(password);
    await this.submit.click();
  }
```

`tests/robot/resources/pages/login_page.resource` (ย่อ):

```robotframework
*** Variables ***
${LOGIN_USERNAME}       id=username
${LOGIN_PASSWORD}       id=password
${LOGIN_BUTTON}         data-testid=login-button

*** Keywords ***
Submit Credentials
    [Arguments]    ${username}    ${password}
    Fill Text    ${LOGIN_USERNAME}    ${username}
    Fill Secret    ${LOGIN_PASSWORD}    $password
    Click    ${LOGIN_BUTTON}
```

**ความต่างที่ควรรู้:** `LoginPage.ts` ไม่มี `expect` เลย — ตรงกับกฎ "page object ไม่มี assertion" ของบทนี้ แต่ resource ของ Robot มี keyword ตรวจผลอยู่ด้วย (`Login Should Fail With`, `Logged In User Should Be`) เพราะแนว keyword-driven ต้องการให้ test อ่านเป็นประโยคเหมือน test case ด้วยมือ ทั้งสองแบบใช้ได้ ขอแค่ทีมตกลงกันให้ชัดว่า "ตรวจผล" อยู่ชั้นไหน

## สรุป

- page object = API ตามภาษาของ application ที่ห่อหน้าเว็บ (REF-153); selector อยู่ที่เดียว
- การกระทำคืน `self`, การอ่านคืนข้อมูล, การตัดสินอยู่ใน test
- การรอที่ถูกต้องของแต่ละหน้า (เช่น URL ก่อน summary) ซ่อนอยู่ใน page — test ไม่ต้องรู้
- assertion ที่ "ผ่านได้แม้ระบบพัง" (`[] == []`) ต้องมีตัวยึดค่าที่คาดจริง
- กฎ "ไม่มี selector ในไฟล์ test" ตรวจอัตโนมัติได้

## ทบทวน

1. ShopLab เปลี่ยนปุ่ม login เป็น `data-testid="sign-in"` ต้องแก้กี่ไฟล์ก่อนและหลังบทนี้?
2. ทำไม `LoginPage.login()` ไม่ assert ว่าออกจากหน้า login แล้ว?
3. `CatalogPage.search()` ลบบรรทัด `wait_for_url("search=")` ออก test ยังผ่านบนเครื่องคุณ — อธิบายว่าทำไมนี่ยังเป็นบั๊กของ test

<details>
<summary>เฉลย</summary>

1. ก่อน: ทุกไฟล์ test ที่มี selector นั้น (ที่นี่ `test_ui_login.py` แต่ในโปรเจกต์จริงอาจเป็นสิบไฟล์) · หลัง: `pages/login_page.py` บรรทัดเดียว
2. เพราะ `test_wrong_password_shows_generic_error` ใช้ `login()` เดียวกันโดยคาดว่าจะ **ไม่** ออกจากหน้า — page บอกได้แค่ว่าทำอะไร ส่วนผลที่ถูกต้องขึ้นกับ test แต่ละตัว
3. ถ้าข้อความสรุปของหน้าก่อนค้นหายังไม่ถูกล้างตอน test อ่าน `wait_until_text` จะคืนทันทีด้วยข้อความเก่า และ `product_names()` อาจอ่านสินค้าชุดเก่า — ผ่านหรือไม่ขึ้นกับจังหวะเวลา (race) ซึ่งจะโผล่เป็น flaky ใน CI ที่ช้ากว่า
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M15 · Framework architecture](../modules/M15-framework-architecture.md) — Page Object ใน Playwright, กฎเหล็กของเฟรมเวิร์ก
- Robot Workbook 3.6 — Page Object 3 แบบใน Robot Framework

## อ้างอิง

- REF-153 — Martin Fowler, *PageObject* (bliki, 10 Sep 2013)

---

[← 08 · Waiting](08-waiting.md) · [10 · Reports for CI →](10-reporting.md)

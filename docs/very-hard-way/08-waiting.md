# 08 · Waiting

> รอ "เงื่อนไข" ไม่ใช่รอ "เวลา" — แล้วซ่อนการรอไว้ในทุก action ให้ test ไม่ต้องคิดเรื่องนี้อีก

**โมดูล:** 4 · The Framework · **เวลา:** ~90 นาที · **ต้องมี:** ShopLab (T1), chromedriver (T2) · **บทก่อนหน้า:** [07 · WebDriver by hand](07-webdriver.md) · **บทถัดไป:** [09 · Page objects](09-page-objects.md)

## ภาพรวม

บท 07 จบด้วย `poll()` ที่ใช้ได้ แต่ต้องจำใส่ทุกจุด ระเบิดเมื่อ element ยังไม่เกิด และไม่บอกว่ารออะไรเมื่อหมดเวลา บทนี้แก้ทั้งหมดด้วย 2 ชั้น: `wait_until()` ที่ใช้ได้กับทุกเงื่อนไข และ **auto-wait** ใน `Browser` แบบเดียวกับแนวคิด actionability ของ Playwright ที่ตรวจว่า element พร้อมก่อนลงมือ (REF-070)

**วัตถุประสงค์:**

- เห็นว่า `time.sleep(n)` ผิดทั้งสองทาง: สั้นไปก็ล้ม ยาวไปก็ช้า
- เขียน `wait_until()` ที่คืนค่า, ข้าม exception ระหว่างรอ, และบอกว่ารออะไรเมื่อหมดเวลา
- ทำให้ `click`/`type`/`text` รอ element ที่ **มีอยู่ + มองเห็น + enabled** เอง
- เข้าใจ stale element และทำไมต้องหา element ใหม่ทุกครั้งที่ลอง

**จบบทนี้คุณจะมี:** `hardway/wait.py`, `Browser` ที่รอเอง, `tests/test_ui_lab.py` ที่ผ่าน 3 รอบติด โดยไม่มี `sleep` สักบรรทัด

## หน้า `/lab` การ์ด 2 · Dynamic loading

เปิด <http://localhost:3000/lab> แล้วดูการ์ดที่ 2 — มี 3 อย่างที่ "ช้าโดยตั้งใจ":

| element | พฤติกรรม |
|---|---|
| `#delayed-enable` | ปุ่ม disabled 3 วินาทีแรก แล้วเปลี่ยนเป็น "I am enabled now"; คลิกแล้วเป็น "Clicked!" |
| `#appeared` | ยังไม่มีใน DOM จนผ่านไป 2.5 วินาที |
| `#start-loading` → `#loaded-text` | คลิกแล้ว spinner หมุนระหว่างรอ server ~2.5 วินาที จึงแสดง "Hello World! Content loaded." |

## ขั้นที่ 1 · test กับ browser ที่ไม่รอ

`tests/test_ui_lab.py`:

```python
"""Dynamic pages: no time.sleep, only waiting for conditions."""
from hardway.asserts import expect_equal


def test_delayed_button_can_be_clicked(driver, base_url):
    driver.get(base_url + "/lab")
    driver.click("#delayed-enable")  # disabled for the first 3 s
    expect_equal(driver.text("#delayed-enable"), "Clicked!", "button text after click")


def test_element_that_appears_later(driver, base_url):
    driver.get(base_url + "/lab")
    expect_equal(driver.text("#appeared"), "I have appeared!", "text of the late element")


def test_dynamic_loading(driver, base_url):
    driver.get(base_url + "/lab")
    driver.click("#start-loading")
    driver.wait_for_text("#loaded-text", "Hello World!")
```

> ⚠️ รันกับ `Browser` ของบท 07 — ทั้ง 3 ตัวจะไม่ผ่าน

```
FAILED test_ui_lab.py::test_delayed_button_can_be_clicked
       button text after click: expected 'Clicked!' but got 'Wait for me'
ERROR  test_ui_lab.py::test_element_that_appears_later
       WebDriverError: no such element: Unable to locate element: {"method":"css selector","selector":"#appeared"}
ERROR  test_ui_lab.py::test_dynamic_loading
       AttributeError: 'Browser' object has no attribute 'wait_for_text'
== 0 passed, 1 failed, 2 errors in 2.36s ==
```

ตัวที่น่ากลัวที่สุดคือตัวแรก — ลองด้วยมือใน REPL แบบบท 07:

```python
>>> wd("POST", f"/session/{sid}/element/{el}/click", {})     # el = #delayed-enable, ยัง disabled
(200, {'value': None})
>>> wd("GET", f"/session/{sid}/element/{el}/text")
(200, {'value': 'Wait for me'})
>>> wd("GET", f"/session/{sid}/element/{el}/enabled")
(200, {'value': False})
```

**คลิก "สำเร็จ" (200) แต่ไม่มีอะไรเกิดขึ้น** chromedriver คลิกที่ปุ่มจริง แต่ปุ่ม disabled ไม่รับ event — ไม่มี error ให้เราจับได้เลย ถ้า test ไม่ได้ตรวจผลหลังคลิก มันจะผ่านทั้งที่ไม่ได้ทำอะไร นี่คือเหตุผลที่ Playwright ตรวจว่า element **enabled** ก่อนคลิก (REF-070)

## ขั้นที่ 2 · ทำไมไม่ใช้ `time.sleep(3)`

```
            เวลาจริงที่ปุ่ม enable (ขึ้นกับเครื่อง/โหลดของ CI)
                 │ เครื่องเรา 3.0 s   │ CI ช่วงคนใช้เยอะ 3.4 s
sleep(3)    ─────┼──────── ✓ ผ่าน     │ ✗ ล้ม (flaky)
sleep(10)   ─────┼────────────────────┼──── ✓ ผ่าน แต่เสีย 7 s × 200 test
wait_until  ─────┼► ✓ ทันทีที่พร้อม   ┼► ✓ ทันทีที่พร้อม     (และมีเพดาน timeout)
```

`sleep` เดาเวลา; `wait_until` ถามซ้ำจนเงื่อนไขเป็นจริง — เร็วเท่าที่ระบบพร้อม และพังเฉพาะเมื่อระบบช้าเกินเพดานจริง ๆ

## ขั้นที่ 3 · `hardway/wait.py`

```python
"""Waiting for a condition instead of sleeping for a guess."""
import time


def wait_until(condition, timeout=5.0, interval=0.1, message="condition", ignore=(Exception,)):
    """Call condition() until it returns something truthy; return that value.

    Exceptions listed in `ignore` count as "not yet" (e.g. the element is not in the DOM yet).
    After `timeout` seconds raise TimeoutError that says what we waited for and the last error seen.
    """
    deadline = time.monotonic() + timeout
    last_error = None
    while True:
        try:
            value = condition()
            if value:
                return value
        except ignore as exc:
            last_error = exc
        if time.monotonic() >= deadline:
            detail = f"; last error: {type(last_error).__name__}: {last_error}" if last_error else ""
            raise TimeoutError(f"timed out after {timeout}s waiting for {message}{detail}")
        time.sleep(interval)
```

เทียบกับ `poll()` ของบท 07:

| | `poll()` | `wait_until()` |
|---|---|---|
| exception ระหว่างรอ | ระเบิดทันที | นับเป็น "ยังไม่พร้อม" และจำไว้ |
| หมดเวลา | คืนค่าสุดท้ายเงียบ ๆ | `TimeoutError` บอก **รออะไร** + error ล่าสุด |
| วัดเวลา | นับรอบ (ช้าลงถ้า `read()` ช้า) | `time.monotonic()` — ไม่เพี้ยนแม้นาฬิกาเครื่องถูกปรับ |

> 💡 `time.sleep(interval)` **ในเฟรมเวิร์ก** ไม่ผิด — มันคือช่วงพักระหว่างถามซ้ำ สิ่งที่ห้ามคือ `sleep` **ใน test** เพื่อเดาว่าระบบจะพร้อมเมื่อไร

> ✅ **Check:** `wait_until() retries until a value comes back`
>
> ✅ **Check:** `wait_until() times out on time and says what it waited for`

## ขั้นที่ 4 · auto-wait ใน `Browser`

แก้ `hardway/webdriver.py`:

**(1)** import และ timeout ของ browser:

```python
from hardway.wait import wait_until
```

```python
class Browser:
    def __init__(self, driver_url=DRIVER_URL, headless=True, timeout=5.0):
        self.driver_url = driver_url.rstrip("/")
        self.timeout = timeout  # how long find/click/text wait before giving up
        ...
```

**(2)** ลบ `click`, `type`, `text` แบบเดิม แล้วใส่ชุดนี้แทน (`find_now`, `find_all`, `texts` คงไว้):

```python
    def find(self, css):
        return wait_until(lambda: self.find_now(css), self.timeout, message=f"element {css!r}")

    def _ready(self, css):
        el = self.find_now(css)
        shown = self._call("GET", self._s(f"/element/{el}/displayed"))
        enabled = self._call("GET", self._s(f"/element/{el}/enabled"))
        return el if shown and enabled else None

    def click(self, css):
        def attempt():  # find again on every try: the old element may have been replaced (stale)
            el = self._ready(css)
            if el:
                self._call("POST", self._s(f"/element/{el}/click"), {})
                return True
            return False
        wait_until(attempt, self.timeout, message=f"{css!r} to be visible and enabled, then click")

    def type(self, css, text):
        def attempt():
            el = self._ready(css)
            if el:
                self._call("POST", self._s(f"/element/{el}/clear"), {})
                self._call("POST", self._s(f"/element/{el}/value"), {"text": text})
                return True
            return False
        wait_until(attempt, self.timeout, message=f"{css!r} to be visible and enabled, then type")

    def text(self, css):
        return self._call("GET", self._s(f"/element/{self.find(css)}/text"))

    def wait_until_text(self, css):
        """Wait until the element has some visible text; return it."""
        return wait_until(lambda: self._call("GET", self._s(f"/element/{self.find_now(css)}/text")),
                          self.timeout, message=f"{css!r} to have text")

    def wait_for_text(self, css, expected):
        return wait_until(lambda: expected in self._call("GET", self._s(f"/element/{self.find_now(css)}/text")),
                          self.timeout, message=f"{css!r} to contain {expected!r}")

    def wait_for_url(self, part):
        return wait_until(lambda: part in self.url, self.timeout, message=f"URL to contain {part!r}")
```

จุดสำคัญ:

- **`attempt()` หา element ใหม่ทุกครั้ง** — ถ้าหาครั้งเดียวแล้ววนรอ แล้วหน้าเว็บวาด DOM ใหม่ระหว่างนั้น เราจะถือ id ของ element ที่ถูกลบไปแล้ว (chromedriver ตอบ `stale element reference`) การรับ CSS selector แทน element id ตั้งแต่บท 07 ทำให้เรื่องนี้ง่าย
- **displayed + enabled** คือ actionability ฉบับย่อ Playwright ตรวจมากกว่านี้ก่อนคลิก — visible, stable, receives events, enabled, not inert (REF-070)
- endpoint `/displayed` ไม่อยู่ในตาราง endpoint หลักของมาตรฐาน แต่อยู่ในภาคผนวก "Element displayedness" ซึ่งระบุว่ามักเปิดเป็น GET ที่ path นี้ (REF-143) — chromedriver รองรับ
- ข้อความ `message=` ทุกตัวขึ้นต้นด้วยสิ่งที่รอ เพื่อให้ `TimeoutError` อ่านเป็นประโยค

> ✅ **Check:** `click() and text() wait for slow elements by themselves`

## ขั้นที่ 5 · ลบการรอออกจาก test

แก้ `tests/test_ui_login.py`: ลบ `import time` และ `poll()` ทิ้ง เพิ่ม `from hardway.wait import wait_until` แล้วแก้ 2 test:

```python
def test_customer_lands_on_catalog_after_login(driver, base_url, customer):
    login(driver, base_url, customer.username, customer.password)
    # not driver.wait_for_url(base_url + "/"): ".../login" contains that too, so it would pass at once
    wait_until(lambda: "/login" not in driver.url, driver.timeout, message="to leave the login page")
    expect_equal(driver.url, base_url + "/", "page after login")


def test_wrong_password_shows_generic_error(driver, base_url, customer):
    login(driver, base_url, customer.username, "wrong-password")
    expect_equal(driver.wait_until_text(ERROR), "Invalid username or password", "login error text")
```

> ⚠️ comment ในตัวแรกมาจากความผิดพลาดจริงตอนสร้างเฉลย: รุ่นแรกใช้ `wait_for_url(base_url + "/")` — แต่ `http://localhost:3000/login` **ก็มี** `http://localhost:3000/` อยู่ในตัว การรอจึงจบทันทีตั้งแต่ยังไม่ได้เปลี่ยนหน้า เงื่อนไขการรอต้องเป็นจริง **เฉพาะ** เมื่อสิ่งที่รอเกิดขึ้นแล้ว — ตรวจเงื่อนไขกับสถานะ "ก่อน" เสมอ

> ✅ **Check:** `no time.sleep() in tests/`
>
> ✅ **Check:** `tests/test_ui_lab.py passes 3 runs in a row`

<details>
<summary>💡 Hint: check "3 runs in a row" ล้มเป็นบางรอบ</summary>

นั่นคือ flaky test ตัวจริง ดูข้อความ `TimeoutError` ว่ารออะไรอยู่: ถ้ารอ `#loaded-text` ให้มี "Hello World!" แต่ timeout 5 วินาทีกับ server ที่ตอบ ~2.5 วินาที ไม่น่าหมดเวลา — ตรวจว่า `wait_for_text` หา element ใหม่ทุกรอบ (`find_now` ใน lambda) ไม่ใช่หาครั้งเดียวก่อน loop
</details>

## ขั้นที่ 6 · ข้อความ error ที่ดีเป็นอย่างไร

ลองพิมพ์ selector ผิดโดยตั้งใจ (`#apeared`) ใน test ชั่วคราว:

```
ERROR  test_typo.py::test_typo
       TimeoutError: timed out after 5.0s waiting for element '#apeared'; last error: WebDriverError: no such element: Unable to locate element: {"method":"css selector","selector":"#apeared"}
```

บรรทัดเดียวบอกครบ: รอนานเท่าไร, รออะไร, และทำไมไม่สำเร็จ — เทียบกับ `poll()` ที่จะคืน `''` เงียบ ๆ แล้วไปล้มที่ assertion ซึ่งชี้ผิดที่

## เรื่องเดียวกันใน Playwright และ Robot

| ที่เราสร้าง | Playwright | Robot Framework (Browser library) |
|---|---|---|
| `wait_until(condition, timeout)` | assertion ที่ลองซ้ำ เช่น `await expect(page).toHaveURL('/', { timeout: 10_000 })` (REF-094) | assertion operator ลองซ้ำ เช่น `Get Url    ==    ...`; รอแบบระบุเอง `Wait For Elements State` (REF-022) |
| auto-wait ก่อน `click`/`type`: displayed + enabled | actionability ก่อน click: element เดียว, Visible, Stable, Receives Events, Enabled, Not Inert (REF-070) | "Playwright will auto-wait before performing actions on elements" (REF-022) |

test ที่ login ช้าโดยตั้งใจ — `tests/playwright/tests/ui/auth.spec.ts`:

```typescript
  test('slow login is handled by auto-waiting, not sleeps', async ({ page, loginPage }) => {
    await loginPage.goto();
    await loginPage.login({ username: 'slow', password: 'Passw0rd!' });
    await expect(loginPage.submit).toBeDisabled(); // button shows "Signing in…" while waiting
    await expect(page).toHaveURL('/', { timeout: 10_000 });
  });
```

ปัญหาเดียวกับขั้น login ของเรา — `tests/robot/resources/pages/login_page.resource`:

```robotframework
Log Out
    Click    ${NAV_LOGOUT}
    # NOT "Wait For Navigation" after the click: on a slow/loaded runner the page may already have
    # navigated before the wait starts, and the keyword then waits for a navigation that never comes.
    # Get Url is an assertion that retries until the URL matches (or times out).
    Get Url    ==    ${BASE_URL}/login
```

หน้า Lab การ์ดเดียวกับบทนี้ — `tests/robot/tests/ui/05_elements_lab.robot`:

```robotframework
Wait For Dynamically Loaded Content
    Click    id=start-loading
    Wait For Elements State    id=loaded-text    visible    timeout=10s
    Get Text    id=loaded-text    ==    Hello World! Content loaded.
```

**ความต่างที่ควรรู้:** auto-wait ของเราเช็กแค่ 2 อย่าง (displayed, enabled) ของ Playwright เช็กมากกว่า — เช่น **Stable** (element หยุดเคลื่อนไหวแล้ว) และ **Receives Events** (ไม่มีอะไรบังอยู่) ซึ่งเป็นสาเหตุ flaky ที่ `wait.py` ของเรายังไม่กัน

## สรุป

- `sleep` เดาเวลา: สั้นไปล้ม ยาวไปช้า — รอเงื่อนไขแทน
- `wait_until` = ถามซ้ำ + ข้าม exception ระหว่างรอ + เพดานเวลา + ข้อความบอกว่ารออะไร
- คลิกปุ่ม disabled ผ่าน WebDriver **ไม่ error** — ต้องตรวจ enabled ก่อนคลิก
- หา element ใหม่ทุกครั้งที่ลอง กัน stale element
- เงื่อนไขการรอที่เป็นจริงอยู่แล้วตั้งแต่ก่อนเหตุการณ์ = ไม่ได้รออะไรเลย

## ทบทวน

1. test มี `time.sleep(2)` ก่อนอ่านผลการค้นหา ผ่านบนเครื่อง dev ทุกครั้ง แต่ล้ม 1 ใน 10 ครั้งใน CI อธิบายและเสนอวิธีแก้
2. ทำไม `click()` ของเราไม่หา element ครั้งเดียวแล้วค่อยวนรอให้ enabled?
3. หลังคลิก "Add to cart" ตัวนับในตะกร้าจาก `2` ต้องเป็น `3` — ถ้าใช้ `wait_until_text(badge)` จะเกิดอะไรขึ้น และควรรอแบบไหน?

<details>
<summary>เฉลย</summary>

1. เวลาตอบของระบบใน CI แกว่ง บางครั้งเกิน 2 วินาที แก้โดยรอเงื่อนไขที่บอกว่าผลมาแล้ว (เช่น ข้อความสรุปผลการค้นหาเปลี่ยน) ด้วย `wait_until`/`wait_for_text` แทน `sleep`
2. ระหว่างรอ หน้าเว็บอาจวาด element ใหม่ id ที่ถือไว้จะ stale การหาใหม่ทุกรอบทำให้คลิกตัวที่อยู่บนหน้าจริงเสมอ
3. `wait_until_text` จะคืน `'2'` ทันที (มี text อยู่แล้ว) — ไม่ได้รอการเปลี่ยนแปลง ต้องรอค่าที่คาด: `wait_for_text(badge, "3")` หรือ `wait_until(lambda: driver.text(badge) == "3", ...)`
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M09 · Playwright fundamentals](../modules/M09-playwright-fundamentals.md) — auto-waiting และ web-first assertions
- [M17 · Flaky tests & debugging](../modules/M17-flaky-tests-debugging.md) — timing เป็นต้นเหตุ flaky อันดับต้น
- Robot Workbook 3.5 — Selenium กับ Browser library รอต่างกันอย่างไร

## อ้างอิง

- REF-070 — Playwright docs: Auto-waiting / Actionability
- REF-143 — W3C WebDriver: Is Element Enabled; Appendix "Element displayedness"

---

[← 07 · WebDriver by hand](07-webdriver.md) · [09 · Page objects →](09-page-objects.md)

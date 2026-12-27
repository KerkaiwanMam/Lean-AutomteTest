# 05 · HTTP client & API tests

> client ที่มองว่า 404 คือ "คำตอบที่ต้องตรวจ" ไม่ใช่ "ความพัง" และจำ cookie ของตัวเองได้

**โมดูล:** 3 · The Drivers · **เวลา:** ~75 นาที · **ต้องมี:** ShopLab (T1) · **บทก่อนหน้า:** [04 · Fixtures](04-fixtures.md) · **บทถัดไป:** [06 · Database checks](06-database.md)

## ภาพรวม

ใน `test_smoke.py` เราเรียก `urllib.request.urlopen` ตรง ๆ ได้ เพราะทดสอบแค่กรณีที่ระบบตอบ 200 แต่ API test ส่วนใหญ่ตรวจ **กรณีที่ระบบต้องปฏิเสธ** — 400, 401, 404, 409 — และหลายกรณีต้อง login ก่อน บทนี้สร้าง `HttpClient` ที่รองรับทั้งสองอย่าง แล้วใช้มันจับบั๊ก 2 ตัวของ ShopLab

**วัตถุประสงค์:**

- เข้าใจว่าทำไม `urlopen` โยน exception เมื่อเจอ 4xx/5xx และจะเปลี่ยนเป็น response ธรรมดาได้อย่างไร
- เก็บ cookie ระหว่าง request ด้วย `http.cookiejar` — และแยก cookie ของแต่ละ user
- เขียน fixture `api` และ `customer` ที่สร้าง user ใหม่ทุก test
- พิสูจน์ว่า test จับบั๊กได้ด้วย Bug Mode

**จบบทนี้คุณจะมี:** `hardway/api.py`, fixture `api` + `customer`, `tests/test_api_cart.py` (4 test)

## เส้นทางของ request

```
test ──► HttpClient.post("/api/cart/items", json=...)
            │  1. ต่อ URL = base_url + path (+ ?query)
            │  2. แปลง dict → JSON bytes, ใส่ Content-Type
            │  3. opener ใส่ cookie จาก CookieJar
            ▼
        ShopLab ──► 201 / 400 / 401 / 404 / 409 ...
            │
            │  4. opener เก็บ Set-Cookie ลง CookieJar
            │  5. 2xx → Response    4xx/5xx → (urllib โยน HTTPError) → เราจับ → Response
            ▼
test ◄── Response(status, headers, body)   ──► .json()  .text
```

## ขั้นที่ 1 · urllib กับ 404

ลองใน REPL (ShopLab เปิดอยู่):

```python
>>> import urllib.request
>>> urllib.request.urlopen("http://localhost:3000/api/products/999999")
```

> ⚠️ คำสั่งนี้จะล้มเหลว

```
  File "...\urllib\request.py", line 613, in http_error_default
    raise HTTPError(req.full_url, code, msg, hdrs, fp)
urllib.error.HTTPError: HTTP Error 404: Not Found
```

เอกสาร Python ระบุว่า handler ตั้งต้นของ urllib เปลี่ยน response ที่เป็น error ทั้งหมดเป็น `HTTPError` exception (REF-144) — เหมาะกับโปรแกรมทั่วไปที่ "404 = ทำงานต่อไม่ได้" แต่ในงานทดสอบ 404 อาจเป็น **ผลที่ถูกต้อง** ที่เราต้อง assert

ข่าวดีคือ `HTTPError` "can also function as a non-exceptional file-like return value" — มี `.code` (status) และอ่าน body ได้ (REF-145) เราจึงจับมันแล้วห่อเป็น response ปกติได้

## ขั้นที่ 2 · `hardway/__init__.py` เก็บค่าตั้งต้น

ตั้งแต่บทนี้หลายไฟล์ต้องใช้ URL ของ ShopLab และ (บท 07) ของ chromedriver ใส่ไว้ที่เดียวใน `hardway/__init__.py`:

```python
"""hardway — a tiny test framework built from the Python standard library only."""
import os

BASE_URL = os.environ.get("BASE_URL", "http://localhost:3000")
DRIVER_URL = os.environ.get("DRIVER_URL", "http://localhost:9515")
```

## ขั้นที่ 3 · `hardway/api.py`

> ⚠️ ตั้งชื่อ `api.py` **ห้าม** ตั้งชื่อ `http.py` — เมื่อรันไฟล์ในโฟลเดอร์ `hardway/` ตรง ๆ ไฟล์ชื่อ `http.py` จะบังโมดูล `http` ของ standard library ที่ `urllib` เองต้องใช้

```python
"""An HTTP client on top of urllib that keeps cookies and never raises on 4xx/5xx."""
import http.cookiejar
import json
import urllib.error
import urllib.parse
import urllib.request

from hardway import BASE_URL


class Response:
    def __init__(self, status, headers, body):
        self.status = status
        self.headers = headers
        self.body = body

    @property
    def text(self):
        return self.body.decode("utf-8", errors="replace")

    def json(self):
        return json.loads(self.body) if self.body else None

    def __repr__(self):
        return f"<Response {self.status} {self.text[:80]!r}>"


class HttpClient:
    def __init__(self, base_url=BASE_URL, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.cookies = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cookies))

    def request(self, method, path, json_body=None, params=None, headers=None):
        url = self.base_url + path
        if params:
            url += "?" + urllib.parse.urlencode(params)
        data = None
        all_headers = {"Accept": "application/json", **(headers or {})}
        if json_body is not None:
            data = json.dumps(json_body).encode("utf-8")
            all_headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, method=method, headers=all_headers)
        try:
            with self.opener.open(req, timeout=self.timeout) as resp:
                return Response(resp.status, dict(resp.headers), resp.read())
        except urllib.error.HTTPError as err:  # 4xx/5xx is an answer to check, not a crash
            return Response(err.code, dict(err.headers), err.read())

    def get(self, path, params=None):
        return self.request("GET", path, params=params)

    def post(self, path, json=None):  # same keyword as popular clients
        return self.request("POST", path, json_body=json)

    def patch(self, path, json=None):
        return self.request("PATCH", path, json_body=json)

    def delete(self, path):
        return self.request("DELETE", path)
```

จุดที่ควรสังเกต:

- จับเฉพาะ `HTTPError` — ส่วน `URLError` (ต่อไม่ติด, timeout) **ปล่อยให้ระเบิด** เพราะนั่นคือสภาพแวดล้อมพัง ไม่ใช่คำตอบของระบบ → runner นับเป็น error (บท 03)
- `__repr__` ทำให้ข้อความ assertion อย่าง `f"login failed: {resp}"` อ่านได้ทันที
- `timeout=10` — request ที่ค้างตลอดไปทำให้ CI ค้างตลอดไป

> ✅ **Check:** `HttpClient.get() returns status and JSON`
>
> ✅ **Check:** `a 404 is a Response, not an exception`

## ขั้นที่ 4 · cookie: ทำไม login แล้วยังเป็น 401

ShopLab ส่ง token กลับมาเป็น cookie `sl_token` หลัง login ลองโดยไม่มี cookie jar:

```python
>>> import json, urllib.request
>>> body = json.dumps({"username": "customer", "password": "Passw0rd!"}).encode()
>>> req = urllib.request.Request("http://localhost:3000/api/auth/login", data=body,
...                              headers={"Content-Type": "application/json"}, method="POST")
>>> urllib.request.urlopen(req).status
200
>>> urllib.request.urlopen("http://localhost:3000/api/auth/me")
urllib.error.HTTPError: HTTP Error 401: Unauthorized
```

login สำเร็จ แต่ request ถัดไปไม่รู้จักเรา — `urlopen` ธรรมดาไม่เก็บ cookie `HttpClient` แก้ด้วย `HTTPCookieProcessor(CookieJar())` ซึ่งรับ `Set-Cookie` และส่ง `Cookie` กลับให้อัตโนมัติ (REF-148)

และเพราะ **แต่ละ `HttpClient` มี jar ของตัวเอง** การสร้าง 2 client = 2 คนที่ไม่รู้จักกัน — ตรงกับที่ต้องใช้ทดสอบเรื่องสิทธิ์ (user A อ่านคำสั่งซื้อของ user B ได้ไหม)

> ✅ **Check:** `one client keeps its cookies; two clients do not share them`

## ขั้นที่ 5 · fixture `api` และ `customer`

เพิ่มใน `tests/fixtures.py` (และ `from hardway.api import HttpClient` ที่หัวไฟล์):

```python
@fixture
def api(base_url):
    """A fresh client (no cookies) for every test."""
    return HttpClient(base_url)


@fixture
def customer(base_url):
    """A brand-new customer account per test, so tests never share a cart."""
    created = HttpClient(base_url).post("/api/test/users", json={}).json()
    client = HttpClient(base_url)
    resp = client.post("/api/auth/login", json={"username": created["username"], "password": created["password"]})
    assert resp.status == 200, f"login of fresh user failed: {resp}"
    client.username = created["username"]
    client.password = created["password"]
    return client
```

`/api/test/users` คือ test hook ของ ShopLab ที่สร้าง user ใหม่ที่ชื่อไม่ซ้ำในคำสั่งเดียว (ปิดไว้ใน production)

## ขั้นที่ 6 · API test ชุดแรก

`tests/test_api_cart.py`:

```python
"""API tests with our own HTTP client."""
from hardway.asserts import expect_equal

KEYBOARD_ID = 2  # ELEC-002 Mechanical Keyboard, stock 20 in the seed data


def test_unknown_product_is_404(api):
    resp = api.get("/api/products/999999")
    expect_equal(resp.status, 404, "status code")


def test_add_to_cart(customer):
    resp = customer.post("/api/cart/items", json={"productId": KEYBOARD_ID, "qty": 2})
    expect_equal(resp.status, 201, "status code")
    expect_equal(resp.json()["items"][0]["qty"], 2, "qty in cart")


def test_cart_rejects_quantity_above_10(customer):
    resp = customer.post("/api/cart/items", json={"productId": KEYBOARD_ID, "qty": 11})
    expect_equal(resp.status, 400, "status code for qty 11")


def test_login_error_does_not_reveal_username(api, customer):
    # a fresh user, not the shared seed user "jane": 5 wrong passwords lock an account,
    # so after a few runs every test that logs in as jane would fail
    unknown = api.post("/api/auth/login", json={"username": "nobody-here", "password": "x"})
    wrong = api.post("/api/auth/login", json={"username": customer.username, "password": "wrong-password"})
    expect_equal(unknown.json()["error"]["message"], wrong.json()["error"]["message"],
                 "message for unknown user vs wrong password")
```

```powershell
python -m hardway.runner tests -k test_api_
```

> ✅ **Check:** `tests/test_api_*.py pass (3+ tests)`

## ขั้นที่ 7 · test ที่ดีต้องแดงเมื่อระบบผิด

เปิด Bug Mode ของ ShopLab แล้วรันอีกครั้ง:

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/config -ContentType application/json -Body '{"bugMode":true}'
python -m hardway.runner tests -k test_api_
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/reset
```

บรรทัดสุดท้ายไม่ใช่แค่ปิด Bug Mode แต่ **reset ทั้งข้อมูลและ config** กลับเป็น seed — เพราะการรันบนระบบที่มีบั๊กอาจทิ้งความเสียหายไว้ (เช่น บท 06: ยกเลิกคำสั่งซื้อแล้ว stock ไม่คืน)

```
FAILED test_api_cart.py::test_cart_rejects_quantity_above_10
       status code for qty 11: expected 400 but got 201
FAILED test_api_cart.py::test_login_error_does_not_reveal_username
       message for unknown user vs wrong password: expected 'Wrong password' but got 'User not found'
```

test สองตัวจับบั๊กได้สองตัว และข้อความ assertion จากบท 02 ก็บอกเรื่องทั้งหมดโดยไม่ต้องเปิดโค้ด

> ✅ **Check:** `API tests fail when ShopLab Bug Mode is ON`

> ⚠️ **reset ทุกครั้งหลังใช้ Bug Mode** ถ้าลืม test ทุกบทหลังจากนี้จะล้มโดยที่โค้ดคุณไม่ผิด (checker เปิด Bug Mode แล้ว reset คืนให้เองเสมอ)

## เรื่องจริงจากการสร้างคอร์สนี้: test ที่ผ่านรอบแรก แต่ล้มรอบที่ 3

เฉลยรุ่นแรกของ `test_login_error_does_not_reveal_username` ใช้ user `jane` จาก seed data มันเขียวในรอบแรกและรอบสอง แล้วรอบที่สามก็ล้มแบบนี้:

```
FAILED test_api_cart.py::test_login_error_does_not_reveal_username
       message for unknown user vs wrong password: expected 'Account is locked. Please contact support.' but got 'Invalid username or password'
```

ShopLab ล็อกบัญชี customer หลังใส่รหัสผิดติดกัน 5 ครั้ง (REQ-AUTH-05 ใน `practice-app/REQUIREMENTS.md`) test ของเราใส่รหัสผิดให้ `jane` ทุกครั้งที่รัน และ test UI ในบท 07 ก็ทำแบบเดียวกัน — **test ทำให้ข้อมูลเสีย จนตัวเองและ test อื่นล้ม** โค้ดไม่ได้ flaky เลย เพียงแต่ใช้ข้อมูลร่วมกัน

ทางแก้คือสิ่งที่ fixture `customer` ทำ: ทุก test สร้าง user ของตัวเอง → ไม่มีอะไรสะสมข้ามการรัน (หลังแก้ เฉลยรันติดกัน 6 รอบเขียวทุกรอบ) ถ้าต้องล้างข้อมูลทั้งระบบ ShopLab มี `POST /api/test/reset`

## เรื่องเดียวกันใน Playwright และ Robot

| ที่เราสร้าง | Playwright | Robot Framework (RequestsLibrary) |
|---|---|---|
| `HttpClient` คืน response ทุก status ไม่โยน exception | `APIRequestContext` คืน response ทุก status เหมือนกัน (REF-164) | `GET On Session` **ล้มทันที** เมื่อได้ 4xx/5xx (เหมือน urllib) ยกเว้นบอก `expected_status=404` หรือ `expected_status=anything` (REF-169) |
| `CookieJar` แยกต่อ client | `playwright.request.newContext()` ต่อ client | `Create Session` แยก `alias` ต่อ user |
| fixture `customer` | fixture `userApi` (login แล้ว) | keyword `Login Via API    ${user}    alias=...` |

บั๊ก BUG-10 (จำนวนเกิน 10) — `tests/playwright/tests/api/cart-orders.api.spec.ts`:

```typescript
expect((await userApi.addToCart(id, 11)).status()).toBe(400);
```

user สองคนใน test เดียว (โจทย์เดียวกับ capstone E1 ในบท 11) — `tests/robot/tests/api/orders_api.robot`:

```robotframework
Customer Cannot Read Another Customer's Order
    [Documentation]    Guards BUG-08 (IDOR)
    Add To Cart Via API    FASH-001    1
    ${order}=    Checkout Via API
    ${intruder}=    Create Test User
    Login Via API    ${intruder}    alias=intruder
    GET On Session    intruder    /api/orders/${order.json()}[id]    expected_status=404
```

**ความต่างที่ควรรู้:**

- ขั้นที่ 1 ของบทนี้ (urllib โยน `HTTPError` เมื่อเจอ 404) คือพฤติกรรมเดียวกับ RequestsLibrary — ถ้าลืมใส่ `expected_status` test ที่ตั้งใจตรวจ 404 จะล้มที่บรรทัดส่ง request ไม่ใช่ที่บรรทัดตรวจ
- client ของโปรเจกต์ (`ShopLabApi`, `Login Via API`) ส่ง token ใน header `Authorization: Bearer ...` แทนการพึ่ง cookie — แต่หลักเดียวกับบทนี้: **หนึ่ง user = หนึ่ง client** (ดูคอมเมนต์เหนือ fixture `newApi` ใน `test.ts`: แต่ละ client ได้ `APIRequestContext` ของตัวเอง cookie จึงไม่ปนกันระหว่าง user)

## สรุป

- `urlopen` แปลง 4xx/5xx เป็น `HTTPError` — ใน test ต้องจับแล้วคืนเป็น response เพื่อ assert ได้
- จับเฉพาะ `HTTPError` ปล่อย `URLError` (เครือข่ายพัง) ให้เป็น error
- `CookieJar` ต่อ client = session ต่อ user; สอง client = สองคน
- สร้าง test data ใหม่ต่อ test (fixture `customer`) แทนการใช้ user ร่วม
- Bug Mode พิสูจน์ว่า test มีค่า: ต้องเขียวบนระบบดี และแดงบนระบบที่มีบั๊ก

## ทบทวน

1. ทำไม `HttpClient` จับ `HTTPError` แต่ไม่จับ `URLError`?
2. test ตรวจว่า customer A อ่าน `/api/orders/<id ของ B>` ไม่ได้ ต้องใช้ `HttpClient` กี่ตัว เพราะอะไร?
3. test ที่ใช้ user ร่วมกันผ่าน 10 รอบติดแล้วเริ่มล้ม ควรสงสัยอะไรเป็นอันดับแรกก่อนจะเรียกว่า "flaky"?

<details>
<summary>เฉลย</summary>

1. `HTTPError` = ระบบ **ตอบ** แล้ว (มี status ให้ตรวจ) ส่วน `URLError` = ไม่ได้คำตอบเลย (ต่อไม่ติด, DNS, timeout) เป็นปัญหาสภาพแวดล้อมที่ควรเป็น error ไม่ใช่ข้อมูลให้ assert
2. 2 ตัว (หรือ fixture ที่สร้าง user 2 คน) — แต่ละตัวมี cookie jar ของตัวเองจึงเป็นคนละ session; client เดียว login สองครั้งจะเหลือ cookie ของคนหลังเท่านั้น
3. สถานะที่สะสมใน test data (บัญชีถูกล็อก, stock หมด, ตะกร้าเต็ม) — ดู error message ก่อน: ถ้าเห็น "locked"/"out of stock" คือข้อมูลเสีย ไม่ใช่ timing
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M13 · API testing](../modules/M13-api-testing.md) — status code, auth, negative testing
- [M16 · Test data & environments](../modules/M16-test-data-environments.md) — test data factory, การแยกข้อมูล
- [M17 · Flaky tests & debugging](../modules/M17-flaky-tests-debugging.md) — แยก flaky ออกจากข้อมูลเสีย

## อ้างอิง

- REF-144 — Python docs: `urllib.request` (`HTTPDefaultErrorHandler`, `HTTPCookieProcessor`)
- REF-145 — Python docs: `urllib.error` (`HTTPError` ใช้เป็น return value ได้)
- REF-148 — Python docs: `http.cookiejar`

---

[← 04 · Fixtures](04-fixtures.md) · [06 · Database checks →](06-database.md)

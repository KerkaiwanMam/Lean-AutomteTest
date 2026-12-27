# 06 · Database checks

> ทำผ่าน API แต่ตรวจความจริงที่ database — ด้วย connection ที่อ่านได้อย่างเดียว

**โมดูล:** 3 · The Drivers · **เวลา:** ~60 นาที · **ต้องมี:** ShopLab (T1) · **บทก่อนหน้า:** [05 · HTTP client & API tests](05-http-client.md) · **บทถัดไป:** [07 · WebDriver by hand](07-webdriver.md)

## ภาพรวม

API บอกเราได้ว่าระบบ "ตอบ" อะไร แต่บางบั๊กตอบถูกทุกอย่าง แล้วไปผิดที่ข้อมูลเบื้องหลัง เช่น ยกเลิกคำสั่งซื้อได้ 200 แต่ stock ไม่คืน ลูกค้าคนถัดไปจะซื้อสินค้านั้นไม่ได้ทั้งที่ของยังอยู่ในคลัง บทนี้เพิ่ม "ตา" ดวงที่สองให้เฟรมเวิร์ก: อ่าน SQLite ของ ShopLab ตรง ๆ

**วัตถุประสงค์:**

- เขียน `query()` ที่คืนแถวเป็น dict และรับ parameter แบบปลอดภัย
- เปิด database แบบ read-only และเห็นว่าทำไมต้องทำ
- ใช้ fixture แบบ factory ที่เก็บกวาดสิ่งที่ตัวเองสร้าง
- จับบั๊กที่ API มองไม่เห็น

**จบบทนี้คุณจะมี:** `hardway/db.py`, fixture `cod_order` และ `tests/test_db_stock.py`

## รูปแบบ "ทำผ่านหน้าบ้าน ตรวจที่หลังบ้าน"

```
          act (ทำ)                        assert (ตรวจ)
test ──► POST /api/orders ──► ShopLab ──► shoplab.db ◄── query("SELECT stock ...")
     ──► POST /api/orders/1/cancel            ▲
                                              └─ อ่านอย่างเดียว (mode=ro)
```

กติกา: **เขียนข้อมูลผ่านทางที่ผู้ใช้จริงใช้ (API/UI) เท่านั้น** ส่วน DB ใช้ตรวจ ถ้า test แก้ DB ตรง ๆ เราจะทดสอบสถานะที่ระบบจริงอาจไม่มีวันสร้างขึ้น (ตาราง ER ของ ShopLab อยู่ใน M14 §2)

## ขั้นที่ 1 · กับดักของ `sqlite3.connect`

ลองใน REPL ด้วย path ที่สะกดผิด:

```python
>>> import sqlite3, os
>>> c = sqlite3.connect("typo.db")
>>> c.execute("select count(*) from sqlite_master").fetchone(), os.path.exists("typo.db")
((0,), True)
```

> ⚠️ ไม่มี error เลย — `connect` **สร้างไฟล์ database ว่างขึ้นมาใหม่** แล้ว query ต่อไปจะได้ "no such table" หรือแย่กว่านั้น คือได้ผลว่างที่ดูเหมือนถูก (ลบ `typo.db` ทิ้ง)

และ connection ปกติ **เขียนได้** — test ที่พิมพ์ `UPDATE` ผิดเงื่อนไขครั้งเดียว ทำลาย test data ของทุกคน

ทั้งสองปัญหาแก้ด้วยบรรทัดเดียว: เปิดแบบ URI พร้อม `mode=ro` (REF-146) — ไฟล์ที่ไม่มีอยู่จะ error ทันที และทุกคำสั่งเขียนจะถูกปฏิเสธ

## ขั้นที่ 2 · `hardway/db.py`

```python
"""Read-only database checks with sqlite3."""
import os
import pathlib
import sqlite3

DB_PATH = os.environ.get("SHOPLAB_DB", "../practice-app/data/shoplab.db")


def query(sql, params=()):
    """Run one SELECT on a read-only connection and return rows as dicts."""
    uri = pathlib.Path(DB_PATH).resolve().as_uri() + "?mode=ro"
    conn = sqlite3.connect(uri, uri=True, timeout=5)
    conn.row_factory = sqlite3.Row
    try:
        return [dict(row) for row in conn.execute(sql, params)]
    finally:
        conn.close()
```

| โค้ด | ทำไม |
|---|---|
| `Path(...).resolve().as_uri()` | แปลง path (รวม `C:\...` ของ Windows) เป็น `file:///C:/...` ที่ถูกต้อง |
| `?mode=ro` + `uri=True` | read-only (REF-146) |
| `row_factory = sqlite3.Row` | เข้าถึงคอลัมน์ด้วยชื่อได้ (REF-146); `dict(row)` ทำให้เทียบกับ `{"stock": 50}` และพิมพ์ใน assertion ได้สวย — ค่าตั้งต้นคืน tuple `(50,)` |
| `params` แยกจาก `sql` | `?` placeholder — ห้ามใช้ f-string ต่อค่าลง SQL (SQL injection และปัญหา quote) |
| เปิด/ปิดต่อ query | ShopLab เขียน DB อยู่ตลอด connection ใหม่เห็นข้อมูลล่าสุดเสมอ และไม่ค้าง lock ไว้ |

ลองเขียน:

```python
>>> from hardway.db import query
>>> query("UPDATE products SET stock = stock WHERE id = -1")
sqlite3.OperationalError: attempt to write a readonly database
```

> ✅ **Check:** `query() returns rows as dicts and takes parameters`
>
> ✅ **Check:** `the connection is read-only`

<details>
<summary>💡 Hint: ได้ "unable to open database file"</summary>

path ผิด — ค่าตั้งต้น `../practice-app/data/shoplab.db` ถูกเมื่อรันจาก `vhw-workspace/` เท่านั้น ตั้ง `$env:SHOPLAB_DB` เป็น path เต็มของ `practice-app\data\shoplab.db` (checker ตั้งให้เองเสมอ) ข้อความนี้คือ `mode=ro` ทำงานถูกต้อง: ไม่สร้างไฟล์ว่างให้แบบขั้นที่ 1
</details>

<details>
<summary>🏛️ เบื้องหลัง: อ่าน DB ระหว่างที่ ShopLab เขียนได้อย่างไร</summary>

ShopLab เปิด SQLite ในโหมด WAL (`PRAGMA journal_mode = WAL` ใน `practice-app/src/db.js`) ผู้อ่านจึงอ่าน snapshot ที่ commit แล้วได้พร้อมกับที่ผู้เขียนกำลังเขียน — และเพราะ test อ่านหลัง API ตอบกลับแล้ว ข้อมูลที่เห็นจึงเป็นผลของ request นั้นแน่นอน
</details>

## ขั้นที่ 3 · fixture แบบ factory ที่เก็บกวาดตัวเอง

test ของบทนี้ต้องสร้างคำสั่งซื้อ ถ้าสร้างแล้วทิ้งไว้ stock ของสินค้าจะลดลงทุกครั้งที่รัน — ตอนสร้างคอร์สนี้ เฉลยรุ่นแรกทำแบบนั้นจริง: stock ของเมาส์ลดจาก 50 → 36 → 33 → 27 ในไม่กี่รอบ และอีกสิบกว่ารอบ test จะเริ่มล้มด้วย `INSUFFICIENT_STOCK` ทั้งที่ระบบไม่มีบั๊ก (เป็นกับดักเดียวกับบัญชีถูกล็อกในบท 05)

ทางแก้คือ fixture ที่คืน **function** ให้ test เรียกกี่ครั้งก็ได้ และจำทุกอย่างที่สร้างไว้เพื่อยกเลิกตอน teardown เพิ่มใน `tests/fixtures.py`:

```python
ADDRESS = {"fullName": "Test Buyer", "phone": "0812345678", "line1": "1 Test Road",
           "district": "Pathum Wan", "province": "Bangkok", "postcode": "10330"}


@fixture
def cod_order(customer):
    """A factory: cod_order(product_id, qty) places a cash-on-delivery order for `customer`.
    Every order it placed is cancelled after the test, so stock does not drain run after run."""
    placed = []

    def place(product_id, qty):
        assert customer.post("/api/cart/items", json={"productId": product_id, "qty": qty}).status == 201
        resp = customer.post("/api/orders", json={"address": ADDRESS, "shippingMethod": "standard",
                                                  "paymentMethod": "cod"})
        assert resp.status == 201, f"POST /api/orders: {resp}"
        placed.append(resp.json())
        return resp.json()

    yield place
    for order in placed:
        customer.post(f"/api/orders/{order['id']}/cancel")  # 409 if the test cancelled it already: fine
```

ใช้ COD (เก็บเงินปลายทาง) เพราะไม่ต้องกรอกบัตร และคำสั่งซื้อ COD เริ่มที่สถานะ `PENDING` ซึ่งยกเลิกได้

## ขั้นที่ 4 · test ที่ API มองไม่เห็นบั๊ก

`tests/test_db_stock.py`:

```python
"""Act through the API, check the truth in the database."""
from hardway.asserts import expect_equal
from hardway.db import query

MOUSE_ID = 1  # ELEC-001 Wireless Mouse, stock 50 in the seed data


def stock_of(product_id):
    return query("SELECT stock FROM products WHERE id = ?", (product_id,))[0]["stock"]


def test_order_is_saved_with_its_items(cod_order):
    order = cod_order(MOUSE_ID, 2)
    rows = query("SELECT product_id, qty FROM order_items WHERE order_id = ?", (order["id"],))
    expect_equal(rows, [{"product_id": MOUSE_ID, "qty": 2}], "order_items rows")


def test_cancel_restores_stock(customer, cod_order):
    before = stock_of(MOUSE_ID)
    order = cod_order(MOUSE_ID, 3)
    expect_equal(stock_of(MOUSE_ID), before - 3, "stock after the order")
    expect_equal(customer.post(f"/api/orders/{order['id']}/cancel").status, 200, "cancel status code")
    expect_equal(stock_of(MOUSE_ID), before, "stock after cancelling")
```

`test_cancel_restores_stock` ไม่ assume ว่า stock เริ่มที่ 50 — มันวัด `before` เอง จึงไม่พังเมื่อ test อื่นหรือคนอื่นซื้อสินค้าเดียวกันไปก่อน

```powershell
python -m hardway.runner tests -k test_db_
```

รัน 3 ครั้งติดกัน แล้วดู stock ที่ <http://localhost:3000/api/products/1> — ต้องเท่าเดิมทุกครั้ง

> ✅ **Check:** `tests/test_db_*.py pass (2+ tests)`

## ขั้นที่ 5 · Bug Mode

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/config -ContentType application/json -Body '{"bugMode":true}'
python -m hardway.runner tests -k test_db_
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/reset
```

```
FAILED test_db_stock.py::test_cancel_restores_stock
       stock after cancelling: expected 36 but got 33
```

(ตัวเลขขึ้นกับ stock ตอนรัน) API ตอบ 200 ทุก request — **มีแต่ DB ที่บอกความจริง** ว่าของ 3 ชิ้นหายไปจากคลัง

> ✅ **Check:** `DB tests fail when ShopLab Bug Mode is ON`

## เรื่องเดียวกันใน Playwright และ Robot

| ที่เราสร้าง | Playwright | Robot Framework (DatabaseLibrary) |
|---|---|---|
| `query()` บน `sqlite3` แบบ read-only | ชุด Playwright ของโปรเจกต์นี้ **ไม่มี** DB test และไม่ได้ติดตั้ง library ฐานข้อมูล (ดู `package.json`) — ตรวจผ่าน API อย่างเดียว | `Connect To Database`, `Query`, `Check Row Count` (REF-170) |
| ทำผ่าน API → ตรวจใน DB | — | แบบเดียวกัน: "act through the API, then prove the data was persisted correctly with SQL" |

`tests/robot/tests/db/database_checks.robot`:

```robotframework
Library             DatabaseLibrary
Suite Setup         Connect To Database    sqlite3    database=${DB_PATH}    isolation_level=${None}
Suite Teardown      Disconnect From Database
...
No Negative Stock Exists
    Check Row Count    SELECT id FROM products WHERE stock < 0    ==    0
```

**ความต่างที่ควรรู้:**

- ชุด Robot เปิด DB แบบปกติ (เขียนได้) ส่วน `query()` ของเราเปิดด้วย `?mode=ro` — ถ้า test พลาดเขียน SQL ที่แก้ข้อมูล ของเราจะ error ทันที ของ Robot จะแก้ข้อมูลจริง
- ทั้งสองแบบมีปัญหาเดียวกับขั้น `cod_order` ของบทนี้: test ที่สร้าง order ต้องเก็บกวาดเอง ไม่อย่างนั้น stock จะลดทุกรอบ

## สรุป

- `sqlite3.connect` กับ path ผิด = สร้าง DB ว่างเงียบ ๆ; `mode=ro` กันทั้งเรื่องนี้และการเขียนโดยไม่ตั้งใจ
- เขียนผ่าน API/UI, ตรวจผ่าน DB
- ใช้ placeholder `?` เสมอ; คืนแถวเป็น dict เพื่อเทียบและรายงานง่าย
- fixture แบบ factory = test สร้างได้หลายชิ้น และ fixture เก็บกวาดทุกชิ้น
- วัดค่า "ก่อน" เองแทนการ assume ค่าจาก seed data

## ทบทวน

1. ทำไมไม่ใช้ `UPDATE products SET stock = 50` ใน setup เพื่อให้ test เริ่มจากค่าที่รู้แน่นอน?
2. test ใช้ `f"SELECT * FROM users WHERE username = '{name}'"` แล้วพังกับ user ชื่อ `o'brien` — อธิบายสาเหตุและวิธีแก้
3. ถ้าลบ `placed.append(...)` ออกจาก `cod_order` อะไรจะเกิดขึ้นในวันแรก และหลังรันไป 1 สัปดาห์ใน CI?

<details>
<summary>เฉลย</summary>

1. (a) connection ของเราเป็น read-only โดยตั้งใจ (b) การแก้ DB ตรง ๆ ข้าม business logic อาจสร้างสถานะที่ระบบจริงไม่มีวันสร้าง และชนกับ test อื่นที่รันพร้อมกัน — ใช้ test hook ของระบบ (`/api/test/reset`) หรือวัดค่าก่อนแทน
2. `'` ในชื่อปิด string ของ SQL ก่อนเวลา → syntax error (และเป็นช่อง SQL injection) แก้ด้วย `query("... WHERE username = ?", (name,))`
3. วันแรกทุกอย่างเขียว (teardown แค่ไม่ทำอะไร) แต่คำสั่งซื้อไม่ถูกยกเลิก stock ลดทุกการรัน → สักวัน test ล้มด้วย `INSUFFICIENT_STOCK` ที่ดูเหมือนสุ่ม ทั้งที่ต้นเหตุคือ teardown หาย
</details>

## เนื้อหาที่เกี่ยวข้อง

- [M14 · Database & data testing](../modules/M14-database-data-testing.md) — ER diagram ของ ShopLab, SQL สำหรับ tester
- [M16 · Test data & environments](../modules/M16-test-data-environments.md) — reset, seed, factory

## อ้างอิง

- REF-146 — Python docs: `sqlite3` (`uri=True`, `mode=ro`, `sqlite3.Row`)

---

[← 05 · HTTP client & API tests](05-http-client.md) · [07 · WebDriver by hand →](07-webdriver.md)

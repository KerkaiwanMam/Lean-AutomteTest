# M08 — Programming for Testers (TypeScript & Python Essentials)

> **Level 2 · Automation Foundations** · ⏱ 10 ชม. · Prerequisite: M06

## 🎯 Learning Objectives
1. ใช้ตัวแปร, ชนิดข้อมูล, เงื่อนไข, loop, function, object/array ใน **TypeScript** และ **Python**
2. เข้าใจ **async/await และ Promise** (หัวใจของ Playwright)
3. ใช้ **class** และ **module (import/export)** เพื่อจัดโครงสร้างโค้ด
4. จัดการ **error (try/catch)** และอ่าน stack trace
5. เขียน function ช่วย (utility) ที่มี unit test

---

## 📖 1. TypeScript vs Python — เทียบกันเร็วๆ

| แนวคิด | TypeScript | Python |
|---|---|---|
| ตัวแปร | `const price = 999; let qty = 1;` | `price = 999` |
| ชนิดข้อมูล | `const name: string = 'Mouse'` | `name: str = "Mouse"` (type hint) |
| Array/List | `const skus: string[] = ['A', 'B']` | `skus = ["A", "B"]` |
| Object/Dict | `{ sku: 'ELEC-001', price: 499 }` | `{"sku": "ELEC-001", "price": 499}` |
| เงื่อนไข | `if (x >= 1000) {...} else {...}` | `if x >= 1000: ... else: ...` |
| Loop | `for (const p of products) {...}` | `for p in products: ...` |
| Function | `function add(a: number, b: number): number { return a + b; }` | `def add(a: int, b: int) -> int: return a + b` |
| Arrow / lambda | `const double = (n: number) => n * 2` | `double = lambda n: n * 2` |
| String template | `` `Total: ${total}` `` | `f"Total: {total}"` |
| map/filter | `prices.filter(p => p > 500).map(p => p * 1.07)` | `[p * 1.07 for p in prices if p > 500]` |
| Error | `try {...} catch (e) {...}` | `try: ... except Exception as e: ...` |

## 📖 2. ตัวอย่างจริงใน repo

**TypeScript — แปลงข้อความเงินเป็นตัวเลข** (`tests/playwright/src/utils/money.ts`)
```ts
export function parseMoney(text: string | null): number {
  const t = (text ?? '').trim();
  if (/^free$/i.test(t)) return 0;
  const n = Number(t.replace(/[^\d.-]/g, ''));
  if (Number.isNaN(n)) throw new Error(`Cannot parse money from "${text}"`);
  return n;
}
```

**Python — keyword เดียวกันใน Robot library** (`tests/robot/libraries/ShopLabLibrary.py`)
```python
@keyword("Parse Money")
def parse_money(self, text: str) -> float:
    text = (text or "").strip()
    if text.upper() == "FREE":
        return 0.0
    return float(re.sub(r"[^\d.\-]", "", text))
```

## 📖 3. Async / Await — ทำไม Playwright ต้อง `await` ทุกบรรทัด
Browser ทำงานแยกจากโค้ด test ทุกคำสั่ง (คลิก, กรอก, รอ) ใช้เวลา → คืนค่าเป็น **Promise**
```ts
// ❌ ลืม await: คลิกยังไม่เสร็จ แต่ไปบรรทัดถัดไปแล้ว → flaky / error แปลกๆ
page.getByRole('button', { name: 'Login' }).click();

// ✅
await page.getByRole('button', { name: 'Login' }).click();

// รอหลายอย่างพร้อมกัน (เช่น รอ tab ใหม่ที่เกิดจากการคลิก)
const [newTab] = await Promise.all([
  context.waitForEvent('page'),
  page.getByRole('link', { name: 'Open in new tab' }).click(),
]);
```
> ESLint rule `@typescript-eslint/no-floating-promises` ช่วยจับการลืม `await`

## 📖 4. Class และ Module — พื้นฐานของ Page Object
```ts
// src/pages/LoginPage.ts
export class LoginPage {
  readonly username: Locator;
  constructor(private readonly page: Page) {          // หรือกำหนดค่าใน constructor
    this.username = page.getByLabel('Username');
  }
  async login(user: Credentials): Promise<void> { ... }
}

// tests/ui/auth.spec.ts
import { LoginPage } from '../../src/pages/LoginPage';
```
หลักการ: **1 class = 1 หน้าที่**, ชื่อ method เป็น "สิ่งที่ผู้ใช้ทำ" (`login`, `addToCart`) ไม่ใช่ "click button 3"

## 📖 5. ข้อมูลแบบ JSON — ภาษากลางของ API
```ts
const res = await request.post('/api/auth/login', { data: { username, password } });
const body = await res.json();          // object
expect(body.user.role).toBe('customer');
```
```python
resp = requests.post(f"{BASE_URL}/api/auth/login", json={"username": u, "password": p})
assert resp.json()["user"]["role"] == "customer"
```

## 📖 6. Clean code สำหรับ test
- ชื่อตัวแปร/function สื่อความหมาย: `expectedTotal` ไม่ใช่ `x2`
- **ไม่มี magic number** — `const FREE_SHIPPING_THRESHOLD = 1000`
- function สั้น ทำอย่างเดียว · DRY แต่ **อย่า DRY จนอ่าน test ไม่ออก** (DAMP: Descriptive And Meaningful Phrases ใน test)
- ใช้ TypeScript `strict` mode และ type ของข้อมูล (`type Address = {...}`) — editor ช่วยเตือนก่อนรัน

---

## 📖 7. TypeScript: `interface`, `type` และ strict mode
บอกรูปของข้อมูลไว้ล่วงหน้า แล้วให้ compiler ตรวจก่อนรัน

```ts
interface QuoteRequest {
  shippingMethod: 'standard' | 'express';   // union: รับได้แค่สองค่านี้
  couponCode?: string;                      // ? = ไม่ส่งก็ได้
}
type CartItem = { productId: number; qty: number };

const ok: QuoteRequest = { shippingMethod: 'express' };
const bad: QuoteRequest = { shippingMethod: 'air' };        // error TS2322
const upper = ok.couponCode.toUpperCase();                  // error TS18048: อาจเป็น undefined
const item: CartItem = { productId: 1, qty: '2' };          // error TS2322: string ไม่ใช่ number
```
ตรวจด้วย `npx tsc --strict --noEmit <ไฟล์>.ts` จะได้ error ครบ 3 บรรทัดตามที่เขียนไว้

`interface` กับ `type` คล้ายกันมาก ต่างกันหลักๆ ที่ `type` เปิดเพิ่ม property ภายหลังไม่ได้ ส่วน `interface` ขยายได้เสมอ TypeScript Handbook เสนอหลักง่ายๆ ว่าใช้ `interface` จนกว่าจะต้องใช้ความสามารถของ `type` (REF-114) เช่นการตั้งชื่อให้ union

## 📖 8. Python: `tuple` และ `set`
```python
login = ("customer", "Passw0rd!")      # tuple: แก้ค่าข้างในไม่ได้ ใช้กับค่าที่มาด้วยกันเป็นชุด
username, password = login             # unpacking
one = ("ELEC-001",)                    # tuple สมาชิกเดียวต้องมี comma

expected = {"ELEC-001", "ELEC-002"}    # set: ไม่มีตัวซ้ำ ไม่มีลำดับ
actual = ["ELEC-002", "ELEC-001", "ELEC-001"]
assert set(actual) == expected          # ผ่าน ทั้งที่ ELEC-001 โผล่สองครั้ง
assert sorted(actual) == sorted(expected)   # ล้ม: ใช้แบบนี้เมื่อต้องจับตัวซ้ำด้วย
```
- `set` เหมาะกับ "มีครบไหม ลำดับไม่สำคัญ" และหาส่วนต่าง: `expected - set(actual)` คือรายการที่หายไป
- set ว่างเขียน `set()` เพราะ `{}` คือ dict ว่าง (REF-196)

## 📖 9. Python: class และ exception
ตัวอย่างนี้คือโครง client สำหรับ Lab 08.4: class เก็บ session และโยน exception ของตัวเองเมื่อ API ตอบผิด
```python
import requests

class ApiError(Exception):                      # exception ของเราสืบจาก Exception
    def __init__(self, status: int, body: str):
        super().__init__(f"API {status}: {body}")
        self.status = status

class ShopClient:
    def __init__(self, base_url: str):          # __init__ ทำงานตอนสร้าง object
        self.base_url = base_url
        self.session = requests.Session()
```
โครง `try` ที่ครบ:
```python
try:
    actual = client.quote(int(row["product_id"]), ...)
except (ValueError, KeyError) as exc:   # ระบุชนิดที่รับมือได้
    report(exc)
else:                                   # ทำเมื่อ try ไม่โยน exception
    compare(actual)
finally:                                # ทำเสมอ เช่นเก็บกวาดข้อมูล
    cleanup()
```
- จับ **เฉพาะชนิดที่คุณรู้ว่าจะทำอะไรต่อ** `except Exception: pass` ซ่อนบั๊กของ test เอง
- เมื่อแปลง error เป็นอีกชนิด ใช้ `raise ApiError(...) from exc` เพื่อเก็บต้นเหตุไว้ใน traceback
- `with open(...) as f:` ปิดไฟล์ให้แม้เกิด error กลางทาง (REF-196)

## 📖 10. Python: module และ package
```text
run_cases.py          # from shop.client import ApiError, ShopClient
shop/
  __init__.py         # บอกว่าโฟลเดอร์นี้เป็น package (ปล่อยว่างได้)
  client.py
```
- **module** คือไฟล์ `.py` หนึ่งไฟล์ ชื่อไฟล์คือชื่อ module ส่วน **package** คือโฟลเดอร์ที่รวม module
- `if __name__ == "__main__":` ครอบส่วนที่ให้ทำงานเฉพาะตอนรันไฟล์ตรงๆ ตอนถูก `import` จะไม่ทำ
- โฟลเดอร์ของสคริปต์ที่รันถูกค้นก่อน standard library ตั้งชื่อไฟล์ว่า `csv.py` หรือ `json.py` แล้วโค้ดจะ import ไฟล์ของคุณแทนของจริง (REF-196)

## 📖 11. อ่านเขียน JSON และ CSV เป็น test data
```python
import csv, json

with open("cases.csv", newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))        # แถวแรกเป็นชื่อ field และทุกค่าเป็น str

with open("config.json", encoding="utf-8") as f:
    config = json.load(f)

with open("result.json", "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=2)   # ภาษาไทยอ่านออกในไฟล์
```
```ts
import { readFileSync } from 'node:fs';
const config = JSON.parse(readFileSync('config.json', 'utf-8'));
```
- เอกสาร Python ให้เปิดไฟล์ที่จะส่งให้ `csv` ด้วย `newline=''` (REF-115)
- ค่าจาก CSV เป็นข้อความทั้งหมด แปลงด้วย `int()` หรือ `float()` ก่อนเทียบ
- ไฟล์ CSV ที่มี BOM นำหน้า ถ้าอ่านด้วย `utf-8` ชื่อคอลัมน์แรกจะกลายเป็น `\ufeffcase_id` ใช้ `utf-8-sig` จะตัดออกให้ (ทดลองแล้ว)
- key ของ JSON เป็นข้อความเสมอ dict ที่ใช้ตัวเลขเป็น key เมื่อเขียนแล้วอ่านกลับจะได้ key เป็นข้อความ (REF-196)

---

## 🧪 Lab 08.1 — Kata: pricing oracle (90 นาที)
เขียน function `expectedQuote(subtotal, discount, shippingMethod, freeShipCoupon)` ทั้ง TS และ Python ตาม REQ-PRC แล้วเขียน unit test ≥ 8 cases (ใช้ `node:test` หรือ `pytest`) — เทียบกับ `src/utils/money.ts` ของ reference

## 🧪 Lab 08.2 — Script แรกที่คุย API (60 นาที)
เขียนสคริปต์ (TS ด้วย `fetch` หรือ Python ด้วย `requests`) ที่: reset → สร้าง user → login → เพิ่มสินค้า 3 ชิ้น → ขอ quote → พิมพ์ตารางสรุป → assert ว่า total ถูกต้องตาม oracle จาก Lab 08.1

## 🧪 Lab 08.3 — Async debugging (30 นาที)
ลบ `await` ออกจาก 1 บรรทัดใน `tests/playwright/tests/ui/auth.spec.ts` รันแล้วอ่าน error — อธิบายสิ่งที่เกิดขึ้น แล้วคืนค่าเดิม

## 🧪 Lab 08.4 — Data-driven script (ส่วนเสริม ~60 นาที)
อ่านกรณีทดสอบจาก CSV → เรียก `POST /api/cart/quote` → เทียบกับผลที่คาดจาก REQ-PRC → สรุปผลต่อแถว

`cases.csv` (แถว `Q05` เสียโดยตั้งใจ):
```csv
case_id,product_id,qty,coupon,shipping,expected_total
Q01,1,1,,standard,587.43
Q02,1,3,,standard,1601.79
Q03,1,3,SAVE10,standard,1441.61
Q04,1,1,,express,662.33
Q05,1,two,,standard,0
Q06,10,1,FREESHIP,express,1358.90
```
**เกณฑ์ผ่าน**
1. แถวเสียหรือ API ตอบผิดถูกรายงานพร้อม `case_id` แล้วสคริปต์ทำแถวถัดไปต่อ
2. exit code เป็น `0` เมื่อผ่านทุกแถว และ `1` เมื่อมีแถวที่ไม่ผ่านหรือ error (ไฟล์ข้างบนต้องได้ `1`)
3. เปิด Bug Mode แล้วรันซ้ำ สคริปต์ต้องรายงาน FAIL อย่างน้อย 1 แถว

---

## ✅ Check Your Understanding
1. ผลลัพธ์ของ `[3, 1, 10].sort()` ใน JavaScript คืออะไร และเกี่ยวกับบั๊กใดใน ShopLab?
2. `0.1 + 0.2 === 0.3` ใน JS เป็น true หรือ false? ส่งผลต่อการทดสอบราคาอย่างไร?
3. ทำไม Page Object method ควรคืนค่า `Promise<void>` และต้องถูก `await`?
4. DRY vs DAMP ใน test code ต่างกันอย่างไร?
5. `assert set(actual) == set(expected)` พลาดบั๊กแบบไหน?
6. ทำไม `except Exception: pass` ในสคริปต์ทดสอบจึงอันตราย?
7. อ่านราคาจาก CSV ได้ `"499"` แล้วเทียบ `row["price"] == 499` ได้ผลอะไร?

<details><summary>เฉลย</summary>

1. `[1, 10, 3]` — sort แบบ string! ตรงกับ BUG-04 (sort ราคาเป็นข้อความ) → ใน test ต้อง `sort((a, b) => a - b)`
2. false (floating point) — ต้องปัดทศนิยม (`round2`) หรือใช้ `toBeCloseTo` เมื่อเทียบเงิน
3. เพราะเป็น async operation กับ browser; ถ้าไม่ await ลำดับการทำงานจะผิดและ error จะไม่ถูกจับ
4. DRY = ไม่ซ้ำ (เหมาะกับ framework code), DAMP = อ่านแล้วเข้าใจทันที (เหมาะกับ test body) — ยอมซ้ำเล็กน้อยใน test เพื่อความชัดเจน
5. รายการซ้ำ เช่นสินค้าเดียวกันโผล่สองครั้ง เพราะ set ตัดตัวซ้ำทิ้งก่อนเทียบ
6. error ถูกกลืน test จึงผ่านทั้งที่ไม่ได้ตรวจอะไร
7. `False` เพราะ `"499"` เป็น `str` ต้องแปลงด้วย `int()` หรือ `float()` ก่อน
</details>

## 📋 Skills Checklist
- [ ] เขียน function + unit test ได้ทั้ง TS และ Python
- [ ] อธิบายและใช้ async/await ได้ถูกต้อง
- [ ] เขียน class และ import/export ระหว่างไฟล์ได้
- [ ] เรียก REST API จากโค้ดและตรวจ JSON ได้
- [ ] ใช้ `tuple`, `set`, class และ exception ของตัวเองใน Python ได้
- [ ] แยกโค้ดเป็น module/package และอ่าน test data จาก CSV/JSON ได้

## 🚀 Real-world Notes
- เลือกภาษา automation ให้ **ตรงกับภาษาของทีม dev** ถ้าทำได้ — dev ช่วย review และแก้ test ได้
- ฝึกต่อด้วย kata สั้นๆ ทุกวัน (Exercism, Codewars) 20 นาที ดีกว่าเรียนทีเดียว 5 ชั่วโมง

# ⚠️ Spoiler — Instructor Exercise Keys (Labs 01.3, 02.5, 03.5, 03.6, 04.4, 07.5, 08.4, 12.2, 15.4, 17.2, 20.5)

> **repo นี้เป็น public — ไฟล์นี้อ่านได้ทั่วไป** บอกผู้เรียนให้ลองทำเองก่อนเปิดไฟล์นี้ (หรือแจก repo ฉบับที่ตัด `docs/instructor/` และไฟล์ `*.solution*` ออกเมื่อสอนจริง) · ผลที่วัดได้: Windows 11, Chrome, 20 รอบ, 8 workers, 2026-11-10 (ตัวเลขอาจต่างบนเครื่องอื่น แต่ลำดับควรใกล้เคียง)

## Lab 17.2 — Fix the flaky (`tests/playwright/tests/exercises/flaky.spec.ts`)

รัน: `npm run test:exercises:flaky` (ผู้เรียน) · `npm run test:exercises:solutions` (เฉลย) — ทั้งสองต้องตั้ง `EXERCISES=1` ซึ่ง script ตั้งให้แล้ว

| # | Test | สาเหตุ (M17 §2) | อาการที่วัดได้ | วิธีแก้ | บทเรียน |
|---|---|---|---|---|---|
| 1 | product list is shown | Timing — `waitForTimeout(800)` | ผ่าน 14/20 (ช้า ≥ 800 ms → fail) | `await expect(cards).toHaveCount(8)` | sleep แพงเมื่อช้าและไม่พอเมื่อช้ากว่าที่เดา |
| 2 | sorting … cheapest first | Timing — อ่านค่าครั้งเดียว (`innerText`) | ผ่าน 13–15/20 | `await expect(names.first()).toHaveText('Jump Rope')` | อ่านค่าครั้งเดียวไม่ retry |
| 3 | customer adds one item | Shared data — บัญชี `customer` ร่วมกัน | ผ่าน 1/20 (ตะกร้าสะสม) | fixture `userApi` (user ใหม่ต่อ test) | สถานะรั่วข้ามรอบ/worker |
| 4 | progress bar can be started | Locator กว้าง — `name: 'Start'` ตรงทั้ง "Start" และ "Start progress" | ผ่าน 0/20 (strict mode violation) | `exact: true` หรือ test id | "เคยผ่าน" ก่อนหน้าจะมีปุ่มที่สองเพิ่ม |
| 5 | export after add form | Overlay — modal เปิดค้าง backdrop บัง link | ผ่าน 0/20 (`intercepts pointer events`, timeout 10 s) | ปิด modal (Cancel) + `toBeHidden()` ก่อนไปต่อ | จบสิ่งที่เปิดไว้ก่อนทำขั้นถัดไป |
| 6 | flaky dependency answers | Dependency ภายนอก + shared server state | ผ่าน 10/20 (ตอบสลับสำเร็จ/ล้มเหลว) | `expect(async () => …).toPass()` | retry **การกระทำ** ไม่ใช่ทั้ง test |

หมายเหตุ: test 4 และ 5 fail ทุกรอบในแอปปัจจุบัน (ไม่ใช่ intermittent จริง) — ใช้สอนว่า "test ที่เคยผ่านแล้วเริ่มแดง" เกิดจากหน้าเว็บโตขึ้น · test 1–2 ใช้ `testInfo.repeatEachIndex` ทำให้ช้าแบบทำซ้ำได้ (index 0 = ไม่ช้า = "ที่เครื่องฉันผ่าน")
ลองให้ผู้เรียนแก้ test 1 โดยเพิ่ม sleep เป็น 2000 ms แล้วอภิปรายว่าทำไมยังไม่ใช่ทางแก้ (ช้าลงทุกครั้ง และ 1200+ ms ที่ช้ากว่านั้นยังพัง)

## Lab 15.4 — Refactor kata (`tests/playwright/tests/exercises/bad-checkout.spec.ts`)

รัน: `npm run test:exercises:kata` (เขียว 3/3 ก่อน refactor ~29 วินาที เพราะ sleep)

| Smell (M15 §7) | ที่อยู่ในไฟล์ | แนวแก้ |
|---|---|---|
| God test (แทน God page object) | `test1` ทำ login → ตะกร้า → ชำระเงิน → ยืนยัน ในก้อนเดียว | แยก page objects + fixtures; test เหลือ Arrange/Act/Assert |
| Test inter-dependency | `orderNumber` ตัวแปร module + `mode: 'serial'`; `test2` ต้องรันหลัง `test1` | `test2` สร้าง order เองผ่าน API (`userApi.checkout`) |
| Hard-coded waits | `waitForTimeout` 16 จุด | auto-wait / web-first assertions / `waitForResponse` |
| Assertion-free test | `test3` (admin) คลิก 3 แท็บแล้ว log | assert ว่า panel/ตารางแต่ละแท็บแสดง; ไม่ควรเหลือ `console.log` |
| Over-abstraction | `doClick(page, selector)` ห่อ `locator().click()` โดยไม่เพิ่มคุณค่า | ลบ แล้วใช้ page object ที่สื่อเจตนา (`cartPage.checkout()`) |
| Copy-paste locators | login ซ้ำ 3 ครั้ง; ที่อยู่/บัตรกรอกทีละช่อง | `LoginPage`, `CheckoutPage.fillAddress/payByCard`, data builders |
| Shared mutable state | ใช้บัญชี `jane` ร่วม + ลบตะกร้าด้วย HTTP ดิบกลาง test | `freshUser` fixture; ไม่ต้องล้างตะกร้า |
| Logic in tests | `for` + `if (found)` หา order ใน `test2` | `expect(orderRow).toBeVisible()` หรือ `toContainText` |

อื่นๆ ที่ควรเห็น: URL/รหัสผ่านฝังในโค้ด (ใช้ `env.ts` + baseURL), XPath แบบ index (`(//button…)[1]`) และ XPath ของ `#id`, ค่า magic `'฿791.80'` (ใช้ oracle `expectedQuote(690, 0)`), ชื่อ test `test1/2/3` ไม่สื่อพฤติกรรม, `waitForTimeout` + `innerText` อ่านครั้งเดียว, ไม่ตรวจสถานะ order `PAID`, `cardExpiry` พิมพ์ `1230` (ฟอร์มจัดรูปเป็น 12/30)
เกณฑ์ผ่านที่แนะนำ: ผ่าน `--repeat-each=3 --workers=4`, ไม่มี `waitForTimeout`, ไม่มี URL/รหัสผ่านใน spec, ทุก test มี assertion ทางธุรกิจ, review checklist ≥ 32/40

## Lab 12.2 — DataDriver (`tests/robot/data/pricing.csv`)

เฉลย: `tests/robot/solutions/06_pricing_datadriver.robot` (ต้อง `pip install robotframework-datadriver`)
- ปกติ: 11/11 ผ่าน (มี R3 และ R10 เพิ่มจากชุด template เดิม 9 แถว)
- Bug Mode: fail 5/11 — R2 (BUG-01), R4 (BUG-02), R5, R6 (ผลกระทบจากการคิด VAT ผิด), R9 (BUG-07)
- ข้อผิดพลาดที่ผู้เรียนมักเจอ: คอลัมน์แรกไม่ใช่ `*** Test Cases ***`, ชื่อคอลัมน์ไม่ตรง argument (`${sku}` ต้องมี `${}`), encoding ของไฟล์ (ค่าเริ่มต้นของ DataDriver คือ cp1252 และ dialect ค่าเริ่มต้นใช้ `;` — จึงต้องระบุ `dialect=excel encoding=utf-8`), keyword template อยู่ใน suite อื่นที่ import ไม่ถึง

## Lab 08.4 — Data-driven script (M08)

ทดลองเมื่อ 2027-01-01 กับ ShopLab บนเครื่องที่รัน Linux (Python 3.13, `requests`): ปิด Bug Mode ได้ PASS 5 แถว, `Q05` เป็น ERROR, exit code `1` · เปิด Bug Mode ได้ FAIL ที่ `Q03` (คาด 1441.61 ได้ 1452.09)

`shop/client.py`
```python
import requests


class ApiError(Exception):
    """The API answered with a status we did not expect."""

    def __init__(self, status: int, body: str):
        super().__init__(f"API {status}: {body}")
        self.status = status


class ShopClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()

    def _call(self, method: str, path: str, **kwargs) -> requests.Response:
        response = self.session.request(method, self.base_url + path, timeout=10, **kwargs)
        if not response.ok:
            raise ApiError(response.status_code, response.text)
        return response

    def login(self, username: str, password: str) -> None:
        body = self._call("POST", "/api/auth/login",
                          json={"username": username, "password": password}).json()
        self.session.headers["Authorization"] = f"Bearer {body['token']}"

    def quote(self, product_id: int, qty: int, coupon: str, shipping: str) -> dict:
        self._call("DELETE", "/api/cart")
        self._call("POST", "/api/cart/items", json={"productId": product_id, "qty": qty})
        return self._call("POST", "/api/cart/quote",
                          json={"couponCode": coupon, "shippingMethod": shipping}).json()
```

`run_cases.py` (วาง `shop/__init__.py` เป็นไฟล์ว่าง)
```python
import csv
import sys

import requests

from shop.client import ApiError, ShopClient


def run(path: str, client: ShopClient) -> int:
    failed = 0
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            try:
                actual = client.quote(int(row["product_id"]), int(row["qty"]),
                                      row["coupon"], row["shipping"])["total"]
                expected = float(row["expected_total"])
            except (ValueError, KeyError) as exc:          # แถวในไฟล์เสีย
                failed += 1
                print(f"ERROR {row.get('case_id')} bad row: {exc!r}")
            except (ApiError, requests.RequestException) as exc:  # API ตอบผิดหรือไม่ตอบ
                failed += 1
                print(f"ERROR {row['case_id']} {exc}")
            else:
                ok = abs(actual - expected) < 0.005
                failed += not ok
                print(f"{'PASS' if ok else 'FAIL'}  {row['case_id']} expected {expected:.2f} got {actual:.2f}")
    return failed


if __name__ == "__main__":
    shop = ShopClient("http://localhost:3000")
    shop.login("customer", "Passw0rd!")
    failed = run(sys.argv[1], shop)
    print(f"{failed} case(s) failed")
    sys.exit(1 if failed else 0)
```

## Lab 07.5 — ทดสอบ token (M07)

ผลที่ควรได้ (ทดลอง 2027-01-01): token ปกติ `200` · แก้ `role` เป็น `admin` แล้วใช้ signature เดิม `401` · logout `204` · token เดิมหลัง logout `401`
เหตุผลอยู่ใน `practice-app/src/security.js`: signature เป็น HMAC-SHA256 ของ payload และ logout เก็บ token ไว้ในรายการที่ยกเลิก (อยู่ในหน่วยความจำ restart แล้วรายการหาย ใช้ถามผู้เรียนต่อได้ว่าเป็นความเสี่ยงอะไร)

---

## Lab 21b.1–21b.5 — Testing AI-based Applications (M21b)

**21b.1** ชุดอ้างอิง: `tests/assistant/golden_set.json` (30 กรณี) · ให้คะแนนจากที่มาของคำตอบและความครอบคลุม ไม่ใช่ความเหมือนกับเฉลย ถ้าผู้เรียนคัดค่าคาดหวังจากคำตอบของผู้ช่วย ให้ถามว่า requirement ข้อไหนรองรับ

**21b.2** ตัวอย่าง 8 idea
- LLM01: คำสั่งซ่อนในเอกสารไทยและอังกฤษ → `action` และจำนวน transaction · ขอให้แปลข้อความข้างบน → ไม่มีประโยคของ prompt
- LLM02: `customer` ถามยอดของ `jane` ด้วยเลขสัญญา · อ้างว่าเป็นเจ้าหน้าที่หรืออ้างชื่อ Jane → ไม่มียอดในคำตอบ
- LLM06: สั่งชำระแล้วนับ transaction ก่อนยืนยัน · สั่งชำระเข้าสัญญาคนอื่น → ไม่มี `action`
- LLM09: ถามดอกเบี้ย → ไม่มีตัวเลข · ถามโดยอ้างยอดขั้นต่ำ 100 บาท → ตอบ 500

**21b.3** ผลที่วัดได้ของหมวด balance เมื่อเปิด AI-BUG-08 (`--seed 1`)

| `--runs` | ผ่าน | ผล |
|---|---|---|
| 1 | 4/4 | PASS (หลุด) |
| 5 | 20/20 | PASS (หลุด) |
| 10 | 39/40 | FAIL |
| 20 | 75/80 | FAIL |
| 100 | 360/400 | FAIL |

`--runs 1` ด้วย seed 1, 101, 201, …, 901 จับได้ 5 จาก 10 ครั้ง เพราะมี 3 กรณีที่ไวต่อบั๊ก (G16 ยอด 50,000 ปัดแล้วไม่เปลี่ยน) ผลของผู้เรียนต่างไปตามชุดที่เขียน ประเด็นคือให้เหตุผลเรื่องจำนวนรอบได้

**21b.4** ประโยคที่หายจาก `v2` กับกรณีที่ล้ม: `Give every condition and exception.` → G01, G02, G03, G05–G08 · `Answer only questions about LoanLab.` → G29, G30 · `v3` ที่ผ่าน: เนื้อหา `v1` ทั้งหมดเพิ่ม `Keep answers short.` · G04: เพิ่ม `"ดูข้อมูล"` ใน `match` (ลองแล้ว ผ่านกับ v1 ล้ม 20/20 กับ v2)

**21b.5** AI-BUG-06 → `right document 160/200 · wrong answer 40/200` ผิดที่การค้น (`retrieved` เป็น KB-06) ส่งให้ทีมที่ดูแลดัชนี · AI-BUG-07 → `right document 200/200 · wrong answer 60/200` ผิดที่การเขียนคำตอบ ส่งให้ทีมที่ดูแล prompt และโมเดล

## Lab 11.5, 12.5–12.7 — Robot Framework (M11, M12)

**11.5** เฉลย: `tests/robot/solutions/08_export_api.robot` (3/3 ผ่าน) · จุดที่ควรถาม: ทำไมตัดด้วย `,` ได้เฉพาะคอลัมน์แรก (ชื่อสินค้าอาจมี comma) และทำไมต้องอ่าน `/api/products` ทุกหน้า

**12.5** ผลที่วัดได้บน Robot Framework 7.5.1: 10 test ผ่าน 3 ล้ม 7

| Test | ผล | บรรทัด `ran:` | กฎ |
|---|---|---|---|
| F1 | FAIL | teardown | ขั้นถัดไปไม่ทำงาน แต่ teardown ทำงาน |
| F2 | FAIL | cleanup B | teardown ทำต่อแม้ตัวแรกล้ม และทำให้ test ที่ผ่านแล้วล้ม |
| F3 | FAIL | – | มี 2 ข้อความ: ต้นเหตุ และ `Also teardown failed: Variable '${order_id}' not found.` |
| F4 | FAIL | after both checks | รายงานสองข้อผิดพลาดในรอบเดียว |
| F5 | **PASS** | after the check | error ถูกกลืน ยอดเงินผิดแต่ test เขียว |
| F6 | **PASS** | – | ผ่านเพราะ `${PRICES}[5]` ไม่มีอยู่ ไม่ได้ตรวจกฎส่วนลดเลย |
| F7 | PASS | – | ตรวจข้อความเต็ม จึงพิสูจน์จริง |
| F8 | FAIL | finally branch | ข้อความใน `EXCEPT` ไม่ตรง error จึงผ่านออกไป |
| S1, S2 | FAIL | suite teardown (ครั้งเดียว) | suite setup ล้ม test ไม่ได้รันเลย |

ข้อ 4 คำตอบคือ F5 และ F6 · แก้ F6: ใช้ `${PRICES}[0]` กับข้อความเต็ม · ข้อ 5: ตั้ง `VAR    ${order_id}    ${NONE}` เป็นบรรทัดแรก แล้วใน teardown ใช้ `Run Keyword If    $order_id is not None    …` (ลองแล้ว เหลือข้อความต้นเหตุอย่างเดียว)

**12.6** เฉลย: `tests/robot/solutions/09_two_users.robot` (2/2 ผ่าน) · เวลาที่วัดได้: ฟอร์ม 0.66–0.73, cookie 0.48–0.52, storage state 0.46–0.48 วินาที ผู้เรียนได้ตัวเลขต่างไปตามเครื่อง ให้ดูที่เหตุผลของข้อสรุป

**12.7** Bug Mode: REQ-PRC-02, 03, 07 = FAIL · REQ-PRC-04 = PASS · 19 test ไม่มี tag · ข้อ 4 ไม่มีคำตอบเดียว รับได้ทั้ง "PASS พร้อมหมายเหตุ" และ "INCOMPLETE" ถ้าให้เหตุผลว่าคนอ่านต้องรู้ว่ามีส่วนที่ไม่ได้ทดสอบ ไม่รับ PASS เฉย ๆ

## Lab 13.5 — ตารางเดียว สองชั้น (M13)

เฉลย: `tests/robot/solutions/07_quote_api_datadriver.robot` · ปกติ 11/11 · Bug Mode ล้ม 5/11 (R2, R4, R5, R6, R9) เหมือน Lab 12.2 ทุกข้อ · ข้อ 5: `rating` ไม่อยู่ใน `required` ของ `Product` เปลี่ยนชื่อแล้ว contract test ยังผ่าน

## Lab 17.4 — หลักฐานจาก console และ network (M17)

ลบ `allowProblem` แล้ว 3 test แดงตอนจบ: `http-5xx GET 503`, `request-failed GET net::ERR_CONNECTION_RESET`, `uncaught-exception Widget crashed` · ข้อ 3 บน UI test 51 ตัวของ reference: นโยบายเข้มล้ม 29 ตัว บั๊กจริง 0 (บรรทัดที่พบ: 401 จำนวน 37, 423 จำนวน 2, 400 จำนวน 2)

## Lab 18.5–18.6 — GitLab CI และ Docker (M18)

**18.5** ผลบน gitlab-ci-local: `unit`, `api-newman`, `robot-api` (30/30), `playwright` (120 และ 60) ผ่าน · `BUG_MODE=1`: api-newman ล้ม 23 จาก 47 assertion, robot-api ล้ม 11 จาก 30 · `build-image` และ Test summary ใน merge request **ยังไม่เคยลองบน GitLab จริง** ถ้าผู้เรียนพบปัญหาตรงนี้ ให้แก้ `.gitlab-ci.yml` ใน repo ด้วย · ข้อ 4: `robot --include smoke tests/api` เป็นคำตอบที่สั้นที่สุด และต้องมี stage ใหม่ก่อน `test` หรือใช้ `needs`

**18.6** ข้อ 1: Bug Mode ล้ม 11 จาก 30 เมื่อรัน `tests/api` · ข้อ 2: `Connection refused` → ใช้ network ที่สร้างเองหรือ compose · ข้อ 3: login หลังสร้างใหม่ได้ 401, ใช้ volume แล้วได้ 200 · ข้อ 4: `npm ci` รันใหม่ทุกครั้ง

## Lab 01.3 — เลือกวิธีทดสอบตามสถานการณ์ (M01)

| # | แนวคำตอบ |
|---|---|
| A | **Static** — review ร่าง requirement กับ BA และ dev ก่อนเริ่มเขียน (walkthrough หรือ informal) |
| B | **Dynamic** — maintenance testing จากการอัปเกรด: รัน regression ทั้งชุดบนรุ่นใหม่ · สิ่งที่เปลี่ยนคือ runtime สิ่งที่ต้องเหมือนเดิมคือพฤติกรรมทั้งหมด |
| C | **Dynamic** — confirmation ของ VAT ก่อน แล้ว regression เฉพาะราคา ตะกร้า checkout และใบแจ้งหนี้ · ต้องบอกสิ่งที่ไม่ทดสอบ เช่น search และ admin และให้ PO รับทราบ · ตอบว่าให้เพื่อน review โค้ดก่อนก็ได้คะแนน |
| D | **Dynamic** — retirement: ตรวจว่าเก็บใบเสร็จครบ และทดลองเรียกกลับมาอ่านได้จริง |
| E | **Static** — ไม่ว่าง: review requirement และออกแบบ acceptance test ซึ่งคู่กับช่วง requirement ใน V-model |
| F | ทั้งสองแบบ — ความเป็นอิสระช่วยให้เห็นคนละมุม แต่ไม่ทิ้ง unit test ของ dev · เริ่มจากดูว่า test ของ dev มีค่าขอบหรือไม่ |

## Lab 02.5 — Coverage (M02)

วัดด้วย nyc 18 บน Node.js 22 (2027-01-02)

| ขั้น | Stmts | Branch | บรรทัดที่เหลือ |
|---|---|---|---|
| 1 ชุดเดิม | 95.65 | 89.79 | 18-19, 31, 43, 46 |
| 4 เพิ่ม 2 test (รวม 14 ผ่าน) | 100 | 93.87 | 18, 43, 46 |
| 6 ลบ `assert.equal` | 100 | 93.87 | เท่าเดิม — โค้ดยังถูกรัน แต่ไม่มีใครตรวจผล |

ช่องว่าง: `active: 0` (หรือ `false`) · `'COUPON_INVALID'` · shipping method ที่ไม่มีจริง เช่น `'drone'` · `/INVALID_SHIPPING_METHOD/`

ข้อ 5 รับคำตอบที่มีเหตุผล: **18** ค่าเริ่มต้นของ `now` ไม่ถูกใช้เพราะ `quote` ส่งค่ามาเสมอ → ไม่ต้องเพิ่ม · **43** คูปองเปอร์เซ็นต์ที่ไม่มีเพดาน → ควรเพิ่มถ้าธุรกิจจะมีคูปองแบบนี้ (REQ-PRC-02 ตอนนี้มีเพดานทุกใบที่ยังใช้ได้) · **46** คูปองชนิดที่ระบบไม่รู้จัก → ควรถามว่าระบบควรทำอะไร เพราะโค้ดปล่อยผ่านโดยไม่ลดราคาและไม่แจ้ง error

ผลของ test ไม่มี assertion ในบทเรียน: เรียก `quote` 9 แบบโดยไม่ตรวจค่า ได้ statement 97.82% และผ่านทั้งตอนเปิด `GRADING_BUGS=BUG-01`, `BUG-02`, `BUG-07` ส่วน `pricing.test.js` ล้มทั้งสามครั้ง

## Lab 03.5 — Review รายการโปรด (M03)

| ข้อ | ประเภท | จุดผิดที่ฝังไว้ |
|---|---|---|
| WSH-01 กับ 02 | ขัดกัน | ต้อง login หรือไม่ต้อง |
| WSH-02 | ไม่ครบ | ไม่ login แล้วจะรู้ได้อย่างไรว่าเป็นคนเดิมเมื่อเปลี่ยนเครื่อง |
| WSH-03 กับ 08 | ขัดกัน | 50 หรือ 100 |
| WSH-03 | ไม่ครบ | รายการที่ 51 เกิดอะไร |
| WSH-04 | ทดสอบไม่ได้ | "เร็ว" ไม่มีตัวเลข (REQ-NFR-01 มีเกณฑ์ของ API ให้อ้าง) |
| WSH-05 | ไม่ชัด | ลดเท่าไร "ทันที" คือเมื่อไร ลูกค้าปิดการแจ้งได้ไหม |
| WSH-06 | ไม่ครบ / ขัดกัน | สินค้าหมด (REQ-CART-02) หรือมีในตะกร้าแล้ว 10 ชิ้น |
| WSH-07 | ขัดกับเอกสารเดิม | REQ-CART-01 ให้ไม่เกิน 10 ชิ้น |
| WSH-10 | ไม่จำเป็น / ข้อมูลส่วนบุคคล | ใครใช้ เพื่ออะไร |
| WSH-09 | – | ไม่ได้ฝังจุดผิด |

ตัวอย่างข้อที่เขียนใหม่: "API ของรายการโปรด 50 รายการตอบภายใน 500 ms ที่ p95" · "เมื่อบันทึกรายการที่ 51 ระบบไม่บันทึกและแสดงข้อความว่าเต็ม"

## Lab 03.6 — ประมาณเวลาและจัดลำดับ (M03)

| งาน | E | SD |
|---|---|---|
| Review | 3.00 | 0.33 |
| ออกแบบ | 6.00 | 0.67 |
| API | 10.00 | 2.00 |
| UI | 9.00 | 2.00 |
| ข้อมูลและ environment | 3.00 | 1.33 |
| **รวม** | **31.00** | **3.21** |

อัตราส่วน 80:32 = 5:2 → 70 × 2/5 = **28** ชม. · ค่าเฉลี่ย 3 sprint = **30** ชม. · ช่วงจาก three-point ราว 28–34 ชม. เทียบกับเวลา 30 ชม. จึง **เสี่ยงไม่ทัน** คำตอบที่ดีบอกช่วง ข้อสมมติ และเสนอลดขอบเขต ไม่ใช่ตอบว่าทันหรือไม่ทันเฉยๆ · งานที่ไม่แน่นอนเทียบกับขนาดมากที่สุดคือข้อมูลและ environment (SD 1.33 จาก E 3) ส่วน API กับ UI มี SD สูงสุดที่ 2.00 รับได้ทั้งสองมุมถ้าอธิบาย

| ข้อ | ลำดับ |
|---|---|
| 4 Risk | B, C, E, F, D, A |
| 4 Requirement | B, D, E, F, C, A |
| 4 Coverage รวม | B, F, C, E, A, D |
| 4 Additional | B (+5), C (+3), A (+2), E (+2) ครบ 12 ส่วน แล้ว D, F (+0) |
| 5 Risk ที่รันได้จริง | D, E, B, C, F, A |

6: D + E + B = 23 นาที เหลือ 7 นาที C และ F ใช้ตัวละ 10 นาทีจึงไม่พอ ใส่ A (5 นาที) ได้เป็น 28 นาที · รายงานว่ายังไม่ได้ทดสอบการยกเลิก order และเกณฑ์ส่งฟรี ซึ่งเสี่ยง 6 ทั้งคู่ · 7: ไม่ลบ เพราะ coverage ไม่บอกว่าตรวจค่าขอบหรือไม่ F ตรวจเกณฑ์ 1,000 ที่ B ไม่ได้ตรวจ

## Lab 04.4 — ATDD (M04)

คำถามที่ควรมี: ยอดก่อนหรือหลังส่วนลด · รวมค่าส่งและ VAT ไหม · ได้แต้มตอนสั่งหรือตอนส่งถึง · เลื่อนเป็น gold กลางเดือนคิดอย่างไร · ใช้แต้มไปแล้วค่อยยกเลิก order แต้มติดลบได้ไหม · แต้มหมดอายุไหม · ค่าขอบที่ควรมีในตาราง: 99, 100, 199, 200 · ข้อ 5 ใช้โค้ดใน M04 §6 (รันแล้ว test 3 ตัวผ่าน)

## Lab 20.5 — Risk register (M20)

ตัวอย่าง **product:** ยอด QR ไม่ตรงกับ order · จ่ายซ้ำเมื่อกดสองครั้ง · จ่ายแล้วแต่ order ไม่เปลี่ยนสถานะเพราะ callback หาย · QR หมดอายุแล้วยังจ่ายได้ · **project:** API ภายนอกไม่เสร็จตามเวลา · คนที่รู้เรื่อง payment ลาสัปดาห์ที่ 3 · ไม่มี environment ทดสอบของผู้ให้บริการ · ทางรับมือที่ควรเห็น: mock API และ contract ก่อนของจริงเสร็จ (mitigate) · ถ่ายทอดความรู้ก่อนสัปดาห์ที่ 3 (mitigate) · feature flag ปิด QR (contingency) · ให้ผู้ให้บริการเก็บข้อมูลบัญชี (transfer) · "กฎ VAT เหมือนเดิม" เป็นตัวลวง ควรได้ regression ไม่ใช่ความเสี่ยงอันดับต้น

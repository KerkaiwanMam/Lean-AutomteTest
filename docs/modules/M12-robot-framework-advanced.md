# M12 — Robot Framework Advanced

> **Level 3 · Tools** · ⏱ 8 ชม. · Prerequisite: M11 · Reference: `tests/robot/`

## 🎯 Learning Objectives
1. ออกแบบ **keyword layers** (business → page/service → library)
2. สร้าง **custom Python library** พร้อม `@keyword`, scope, logging
3. ทำ **data-driven testing** (Test Template, ตาราง, ไฟล์ CSV/Excel ด้วย DataDriver)
4. เขียน **BDD** (Given/When/Then, embedded arguments)
5. รัน **parallel ด้วย pabot** อย่างปลอดภัย
6. ใช้ **listeners**, `--rerunfailed`, tag strategy และ integrate รายงาน

---

## 📖 1. Keyword layers
```
Test case            Customer Buys A Book With A Card                       ← ภาษาธุรกิจ
  Business keywords  Given a logged in customer with "BOOK-001" in the cart ← 04_checkout_bdd.robot
    Page/Service kw  Fill Shipping Address · Pay By Card · Add To Cart Via API   ← resources/pages, resources/api
      Library kw     Fill Text · Click · POST On Session                    ← Browser, RequestsLibrary
```
กฎ: test case **ห้ามมี selector หรือ URL** · page keyword **ห้ามมีกฎธุรกิจ**

โครงสร้างของ reference:
```
tests/robot/
├── libraries/ShopLabLibrary.py          ← custom Python keywords
├── resources/
│   ├── variables.py                     ← env config
│   ├── browser.resource                 ← import Browser ครั้งเดียว (แก้ warning "imported with different arguments")
│   ├── common.resource                  ← เปิด browser, login ผ่าน API + inject cookie
│   ├── api/shoplab_api.resource         ← service keywords (RequestsLibrary)
│   └── pages/*.resource                 ← page objects (locators + actions)
└── tests/{ui,api,db,legacy}/*.robot
```

> 🪜 ทีละขั้นว่าโครงนี้เกิดขึ้นได้อย่างไร (แยก resource → แยกโฟลเดอร์ → `__init__.robot` → variable file → Python library): [Robot Framework ทีละขั้น บท 05–09](../robot-step-by-step/README.md)

### โค้ดนี้ควรไปอยู่ไฟล์ไหน — และห้ามใส่อะไร
คำถามที่ทีมถามกันบ่อยที่สุดคือ "โค้ดนี้วางที่ไหน" ตารางนี้ใช้ชื่อชั้นตามเฉลย workbook ระดับ 3 (`tests/robot/solutions/workbook/L3_layers/`) ซึ่งเป็นโครง 5 ชั้น `locators/ → core/ → pages/ → flows/ → tests/`

| กำลังจะเขียน… | ไปไฟล์ |
|---|---|
| ชื่อ test · tag · "test นี้พิสูจน์อะไร" | `tests/*.robot` |
| ลำดับงานข้ามหลายหน้าจอ (เช่น ค้นสินค้า → ใส่ตะกร้า → ชำระเงิน) | `flows/*_flow.resource` |
| หน้านี้กรอกช่องไหน กดอะไร ตรวจอะไร | `pages/<หน้า>_keywords.resource` |
| CSS / XPath / `data-testid` ของ element | `locators/<หน้า>_locators.resource` |
| เปิด/ปิด browser · login ด้วย token | `core/browser.resource` |
| การรอที่ไลบรารีไม่มีให้ (เช่น รอจนจำนวนนิ่ง) | `core/waits.resource` |
| หา/คลิก element พร้อมข้อความ fail ที่บอกต้นเหตุ | `core/elements.resource` |
| timeout ทุกตัว พร้อมเหตุผล | `core/timeouts.resource` |
| ตรรกะที่ unit test ได้โดยไม่เปิด browser (เทียบค่า แปลงวันที่) | `libraries/*.py` |
| ข้อมูลทดสอบ | `data/*.csv` หรือสร้างผ่าน API ใน setup |
| สคริปต์ประกอบ เช่น สรุปผล วัด flaky | `tools/*.py` |
| ใบรับหน้าจอใหม่ ([แม่แบบ](../templates/new-screen-intake.md)) | `intake/<หน้า>.md` |

| ไฟล์ | ห้ามมี | เพราะ |
|---|---|---|
| `tests/*.robot` | locator · URL · `Sleep` · ลูปยาว | test ต้องอ่านเหมือนเอกสาร 3–5 บรรทัดจบ |
| `locators/*` | keyword · `IF` · การคำนวณ | เป็นข้อมูลล้วน มีตรรกะเมื่อไรแปลว่าวางผิดชั้น |
| `core/*` | ความรู้ของหน้าจอใดหน้าจอหนึ่ง | core ใช้ได้กับทุกหน้าจอ ถ้าต้องรู้จักหน้าใดหน้าหนึ่ง ตรรกะนั้นควรอยู่ใน `pages/` |
| `core/core.resource` | keyword ของตัวเอง แม้แต่ตัวเดียว | เป็นไฟล์รวม import ล้วน วันที่มี keyword ตัวแรก มันจะกลายเป็นถังรวมของทุกอย่าง |
| `libraries/*.py` | การ import Selenium / Browser | แตะ browser เมื่อไร unit test ไม่ได้ ก็หมดเหตุผลที่แยกออกมา |
| ทุกไฟล์ | รหัสผ่าน · token · ข้อมูลลูกค้าจริง | ไฟล์ถูกคัดลอก แชร์ และแนบไปกับผลทดสอบได้ง่ายกว่าที่คิด — ใช้ตัวแปรสภาพแวดล้อม |

> ตารางนี้ดัดแปลงจากคู่มือหน้างานของผู้เขียนคอร์ส เปลี่ยนชื่อไฟล์ให้ตรงกับเฉลย workbook · ฝึกใช้จริงใน [Workbook 3.4 และ 3.8](../exercises/robot/workbook.md)

## 📖 2. Custom Python library
```python
from robot.api.deco import keyword, library
from robot.api import logger

@library(scope="GLOBAL", auto_keywords=False)
class ShopLabLibrary:
    @keyword("Expected Quote")
    def expected_quote(self, subtotal, discount=0, shipping_method="standard", free_ship_coupon=False):
        ...
        logger.info(f"Expected quote: {result}")
        return result
```
- `scope`: `GLOBAL` (instance เดียวทั้ง run) / `SUITE` / `TEST`
- `auto_keywords=False` → เฉพาะ method ที่มี `@keyword` เป็น keyword (ปลอดภัยกว่า)
- ชนิดของ argument (REF-107): ค่าที่พิมพ์ตรง ๆ ใน test data เป็น **string** · ค่าที่ส่งเป็นตัวแปรคงชนิดจริง (`${5}` = int) · Robot แปลงชนิดให้ตาม **type hint** (`def f(self, n: int)`) หรือตามชนิดของ **default value** — ในตัวอย่างข้างบน `discount=100` จึงเป็น int และ `free_ship_coupon=True` เป็น bool แต่ `subtotal` ที่ไม่มีทั้งสองอย่างยังเป็น string
- เมื่อไรควรเขียน Python: คำนวณ, parse, วันเวลา, สุ่มข้อมูล, เรียก SDK/โปรโตคอลพิเศษ, logic ที่มี if/loop เยอะ

## 📖 3. Data-driven testing
**Test Template** (ดู `03_cart_pricing.robot`)
```robotframework
*** Settings ***
Test Template       Cart Total Should Follow Pricing Rules

*** Test Cases ***                          SKU         QTY    COUPON       SHIPPING    DISCOUNT    FREESHIP    MESSAGE
R2 Exactly On Threshold (BUG-01)            ELEC-003    1      ${NONE}      standard    0           False       ${NONE}
R4 Discount Applied Before VAT (BUG-02)     ELEC-003    1      SAVE10       standard    100         False       Coupon SAVE10 applied
```
**[Template] ใน test เดียว** — หลายแถว = หลายรอบใน test เดียว (ดู `01_login.robot`)
**DataDriver** (`pip install robotframework-datadriver`) — อ่าน CSV/Excel แล้วสร้าง test case ให้อัตโนมัติ เหมาะเมื่อ BA ดูแลตารางข้อมูลเอง
```robotframework
Library    DataDriver    file=../data/pricing.csv    dialect=excel
Test Template    Cart Total Should Follow Pricing Rules
```

## 📖 4. BDD และ Embedded arguments
```robotframework
*** Test Cases ***
Customer Buys A Book With A Card
    Given a logged in customer with "BOOK-001" in the cart
    When the customer checks out paying by card    ${VALID_CARD}
    Then the order is confirmed with status "PAID"

*** Keywords ***
A Logged In Customer With "${sku}" In The Cart
    ...
```
Robot ตัดคำ Given/When/Then/And/But ออกเอง · argument ฝังในชื่อ keyword อ่านเป็นภาษาธรรมชาติ

## 📖 5. Parallel with pabot
```bash
# activate venv ก่อนเสมอ! (pabot เรียก "robot" จาก PATH)
curl -X POST http://localhost:3000/api/test/reset
pabot --processes 4 --outputdir results --variable RESET_DATA:False --exclude legacy tests
pabot --testlevelsplit --processes 8 tests        # แบ่งระดับ test case (ละเอียดกว่า suite)
```
ผลจริงของ reference: **44 tests · ต่อเนื่อง 93 วินาที → pabot 4 processes 32 วินาที**

**เงื่อนไขของการรันขนาน**
- test ต้อง **อิสระ** — ใช้ `Create Test User` ต่อ test, ไม่แชร์ตะกร้า
- ห้าม reset DB ระหว่างรัน — `__init__.robot` จะ reset ทุก process! (จึงมีตัวแปร `RESET_DATA`)
- ทรัพยากรที่ต้องใช้คนเดียว → `PabotLib` (`Acquire Lock`, `Run Setup Only Once`, value sets)

## 📖 6. Listeners & hooks
Listener = Python class ที่ Robot เรียกเมื่อ start/end suite/test/keyword — ใช้ส่งผลเข้า Jira/Xray/Slack, เก็บ metric, แนบ log
```python
class SlackOnFailure:
    ROBOT_LISTENER_API_VERSION = 3
    def end_test(self, data, result):
        if result.failed:
            post_to_slack(f"❌ {result.full_name}: {result.message}")
```
`robot --listener listeners/SlackOnFailure.py tests`

> โค้ดเก่ามักใช้ `result.longname` — ตั้งแต่ RF 7.0 ให้ใช้ `full_name` แทน (REF-074)

## 📖 7. Tag strategy
| Tag | ใช้ |
|---|---|
| `smoke` | รันทุก PR (< 5 นาที) |
| `regression` | nightly |
| `ui`, `api`, `db` | เลือกตามชั้น |
| `REQ-PRC-03` | traceability |
| `known-issue`, `flaky` | quarantine (`--exclude flaky` + `--noncritical` ในเวอร์ชันเก่า / `--skiponfailure` ใน RF 4+) |

```bash
robot --include smokeANDui --exclude legacy tests
robot --skiponfailure flaky tests
```

---

## 🧪 Lab 12.1 — Custom library (60 นาที)
เพิ่ม keyword ใน `ShopLabLibrary.py`: `Luhn Check Digit`, `Generate Valid Card Number` (prefix 4242…), `Order Number Should Be Valid` — เขียน test ที่ใช้ทั้ง 3 keyword

## 🧪 Lab 12.2 — DataDriver (45 นาที)
ไฟล์ข้อมูลพร้อมใช้: [`tests/robot/data/pricing.csv`](../../tests/robot/data/pricing.csv) (11 แถว = decision table ของ REQ-PRC)
1. `pip install robotframework-datadriver`
2. สร้าง suite ใหม่ที่ import `DataDriver    file=../data/pricing.csv    dialect=excel    encoding=utf-8` + `Test Template` แล้วย้าย keyword `Cart Total Should Follow Pricing Rules` ไปไว้ใน resource
3. เพิ่ม row ใหม่ใน CSV (เช่น `SAVE10` กับ BOOK-004) โดยไม่แตะไฟล์ .robot → ต้องมี test case ใหม่ปรากฏ
4. รันใน Bug Mode — แถวใดที่ fail?

กฎของ CSV: คอลัมน์แรกต้องชื่อ `*** Test Cases ***` · ชื่อคอลัมน์ที่เหลือต้องตรงกับ argument ของ template keyword (`${sku}` …) · `${NONE}` ในเซลล์ถูกแปลงเป็นค่า None · เฉลยสำหรับผู้สอน: `tests/robot/solutions/06_pricing_datadriver.robot`

## 🧪 Lab 12.3 — BDD suite (45 นาที)
เขียน `registration_bdd.robot` 4 scenarios แบบ Given/When/Then ด้วย embedded arguments

## 🧪 Lab 12.4 — Parallel (30 นาที)
รัน suite ทั้งหมดแบบปกติและแบบ pabot 2/4/8 processes บันทึกเวลา · ลองลบ `RESET_DATA:False` แล้วอธิบายผลที่เกิดขึ้น · ฝึกต่อเรื่อง lock, value set, setup ครั้งเดียว และลำดับ suite ที่ [Workbook ระดับ 8](../exercises/robot/workbook.md#ระดับ-8--รันขนาน-วัดความเสถียร-และตัดสินใจระดับทีม--95-ชม) (8.1–8.4)

---

## ✅ Check Your Understanding
1. ทำไม test case ไม่ควรมี selector?
2. argument ที่ส่งจาก Robot เข้า Python เป็น type อะไรถ้าไม่มี type hint?
3. ทำไม `__init__.robot` ที่ reset DB เป็นปัญหาเมื่อใช้ pabot?
4. Listener ใช้ทำอะไรได้บ้าง ยก 3 ตัวอย่าง
5. เมื่อไรควรใช้ DataDriver แทน Test Template ปกติ?

<details><summary>เฉลย</summary>

1. UI เปลี่ยน → ต้องแก้ทุก test; test อ่านยาก; ผิดหลักแยกชั้น
2. `str` ถ้าพิมพ์ค่าตรง ๆ และไม่มี default value (ถ้าส่งเป็นตัวแปร จะคงชนิดจริง) · Robot Framework 3.1+ แปลงให้ตาม type hint หรือชนิดของ default value
3. pabot รัน suite setup ของ `__init__` ในทุก process → reset ข้อมูลกลางคันขณะ process อื่นกำลังทดสอบ
4. ส่งผลเข้า test management, แจ้ง Slack/Teams, เก็บเวลา keyword, แนบ artifact, เปลี่ยนสถานะ test ตามเงื่อนไข
5. เมื่อข้อมูลเยอะ/ถูกดูแลโดยคนนอกทีม automation (BA) หรือข้อมูลมาจาก Excel/CSV ที่เปลี่ยนบ่อย
</details>

> 🏋️ แบบฝึกเพิ่มเติมตั้งแต่ระดับเริ่มต้นถึงระดับโปร (49 แบบฝึก ใช้คู่กับคู่มือ Robot Framework 22 บท และ SeleniumLibrary · 3.8 เพิ่มหน้าจอใหม่ด้วยใบรับ · 6.6 ย้ายตรรกะจาก Evaluate เป็น Python library พร้อม parity test · ระดับ 8 = pabot, วัด flaky, ด่านกันพลาด, ตัดสินว่าจะ automate อะไร, รายงานหน้าเดียว) อยู่ที่ [Robot Framework Workbook](../exercises/robot/workbook.md) · งานที่ให้คะแนน: [Robot Framework Assignments](../exercises/robot/assignments.md)

## 📋 Skills Checklist
- [ ] ออกแบบ keyword 3 ชั้นได้
- [ ] เขียน Python library ที่มี logging และ type hints
- [ ] ทำ data-driven ด้วย Template และ DataDriver
- [ ] รัน pabot ได้ถูกต้องและอธิบายข้อควรระวัง

## 🚀 Real-world Notes
- องค์กรใหญ่มักมี **"keyword library กลาง"** เป็น Python package แยก version — หลายทีมใช้ร่วมกัน
- ใช้ **Robot Framework + Browser** สำหรับ web, **RequestsLibrary** สำหรับ API, **SSHLibrary** สำหรับ server/batch job, **DatabaseLibrary** สำหรับ data — ทั้งหมดใน report เดียว คือจุดขายที่ Playwright ทำไม่ได้ง่ายๆ

- **Robot ไม่ใช่คู่แข่งของ Playwright — อยู่คนละชั้น:** Robot Framework เป็น **ตัวรันเทสต์** (suite, setup/teardown, tag, รายงาน) และไม่รู้จักเว็บเลย ส่วนการคุม browser เป็นงานของ **SeleniumLibrary** (คุยผ่าน W3C WebDriver) หรือ **Browser library** (ใช้ Playwright ข้างใน) การเลือก Robot จึงไม่ได้ผูกทีมไว้กับ Selenium
- **เลือกเครื่องมือด้วย 4 คำถาม** (ตอบด้วยข้อกำหนดของงาน ไม่ใช่ "บริษัทใช้อันนี้"):

  | ถาม | ถ้าคำตอบคือ… | เครื่องมือที่เหมาะ |
  |---|---|---|
  | ใครต้องอ่านและแก้ test | tester ที่ไม่เขียนโค้ด หรือต้องส่งหลักฐานให้ผู้ตรวจ | Robot Framework (+ Browser หรือ SeleniumLibrary) |
  | ทีมถนัดภาษาอะไร | JS/TS ทั้งทีม · หรือ Python/Java/.NET | Playwright (มีทุกภาษานี้) · Cypress เขียนด้วย JavaScript เท่านั้น |
  | ต้องรองรับ browser/อุปกรณ์แค่ไหน | ต้องมี WebKit (Safari) หรือจำลองมือถือ | Playwright — มี Chromium, Firefox, WebKit และจำลองอุปกรณ์ในตัว · Cypress รองรับ WebKit แบบทดลองเท่านั้น และ `cy.viewport` เปลี่ยนแค่ขนาดหน้าจอ |
  | ต้องการหลายแท็บ หลาย origin หรือรันขนาน | หลายแท็บ / หลายโดเมนในเทสต์เดียว | Playwright หรือ Robot · Cypress คุมได้ทีละ browser, ผูกแต่ละเทสต์กับ superdomain เดียว (ข้ามด้วย `cy.origin()`) และ `--parallel` ต้องบันทึกผลขึ้น Cypress Cloud |

- **แปลงแนวคิดจาก Robot ไป Playwright** — สิ่งที่เรียนใน M11–M12 ย้ายไปได้แทบทั้งหมด เปลี่ยนแค่ชื่อคำสั่ง:

  | แนวคิด | Robot + SeleniumLibrary | Playwright (M09–M10) |
  |---|---|---|
  | หา element จากสิ่งที่ผู้ใช้เห็น | `xpath://button[normalize-space(.)='Search']` | `page.getByRole('button', { name: 'Search' })` |
  | เล็งกล่องแม่ก่อนลงลูก | predicate ใน XPath (Workbook 3.7) | `locator('.item').filter({ hasText: 'Amount' }).locator('input')` |
  | รอจนพร้อม | เขียน `Wait Until ...` เอง | รอ actionability ให้อัตโนมัติ — แต่ **สถานะทางธุรกิจ** (ข้อมูลโหลดครบ) ยังต้องรอเอง |
  | แยก locator ออกจาก test | `locators/*.resource` | Page Object Model — แนวคิดเดียวกัน |
  | หลักฐานตอนพัง | `run_on_failure` + `Capture Page Screenshot` | `trace: 'retain-on-failure'` + Trace Viewer |

  ความเข้าใจผิดที่พบบ่อย: "Playwright รอให้เองแล้ว จะไม่มี flaky" — ไม่จริง มันรอให้ element พร้อมรับคำสั่ง แต่ไม่รู้ว่าตารางโหลดครบหรือ backend ตอบแล้วหรือยัง (ดูหน้าที่ไม่มีสัญญาณหลังเปลี่ยน filter ใน Workbook 3.8)

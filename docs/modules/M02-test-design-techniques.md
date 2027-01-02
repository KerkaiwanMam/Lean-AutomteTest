# M02 — Test Design Techniques

> **Level 1 · Foundations** · ⏱ 9 ชม. · Prerequisite: M01 · ISTQB CTFL บทที่ 4
> โมดูลที่ **สำคัญที่สุด** ของหลักสูตร — automation ที่ดีเริ่มจาก test case ที่ดี

## 🎯 Learning Objectives
1. ใช้ **Equivalence Partitioning (EP)** และ **Boundary Value Analysis (BVA)** กับ field จริงได้
2. สร้าง **Decision Table** จาก business rule ที่มีหลายเงื่อนไข
3. วาด **State Transition Diagram/Table** และหา valid/invalid transitions
4. ใช้ **Pairwise testing** ลดจำนวน combination
5. ใช้เทคนิค **experience-based**: error guessing, exploratory testing, checklist
6. เลือกเทคนิคให้เหมาะกับความเสี่ยง และเขียน test case ที่ **automate ได้**
7. วัด **statement coverage** และ **branch coverage** แล้วบอกได้ว่าควรเพิ่ม test ตรงไหน และตัวเลขไม่ได้บอกอะไร

---

## 📖 1. ภาพรวมเทคนิค

| กลุ่ม | เทคนิค | ใช้เมื่อ |
|---|---|---|
| **Black-box** (จาก spec) | EP, BVA, Decision Table, State Transition, Pairwise, Use Case | มี requirement / ไม่ดูโค้ด |
| **White-box** (จากโค้ด) | Statement / Branch coverage | Unit test, วัดว่า test ครอบคลุมโค้ดแค่ไหน |
| **Experience-based** | Error guessing, Exploratory, Checklist | เสริม black-box, spec ไม่ครบ, เวลาจำกัด |

## 📖 2. Equivalence Partitioning (EP)

แบ่งค่าอินพุตเป็น "กลุ่ม" ที่ระบบน่าจะทำงานเหมือนกัน แล้วทดสอบ **ตัวแทน 1 ค่าต่อกลุ่ม**

**ตัวอย่าง REQ-REG-01 — username 4–20 ตัว [A-Za-z0-9_]**

| Partition | ตัวอย่าง | คาดหวัง |
|---|---|---|
| ✅ ความยาว 4–20, อักขระถูกต้อง | `tester_01` | ผ่าน |
| ❌ สั้นกว่า 4 | `abc` | error |
| ❌ ยาวกว่า 20 | `a` × 21 | error |
| ❌ มีอักขระต้องห้าม | `test-er`, `ทดสอบ`, `te st` | error |
| ❌ ว่าง | `` | error |
| ❌ ซ้ำกับที่มีอยู่ (ไม่สนตัวพิมพ์) | `CUSTOMER` | 409 |

> กฎ: invalid partition ให้ทดสอบ **ทีละตัว** (ถ้ารวมหลาย invalid ใน case เดียว จะไม่รู้ว่า error มาจากอะไร)

## 📖 3. Boundary Value Analysis (BVA)

บั๊กชอบอยู่ที่ "ขอบ" (`<` vs `<=`) — ทดสอบค่าที่ขอบและติดขอบ

- **2-value BVA:** ขอบ + ค่าถัดไปนอกขอบ → สำหรับช่วง 18–60: `17, 18, 60, 61`
- **3-value BVA:** ก่อนขอบ/ขอบ/หลังขอบ → `17, 18, 19, 59, 60, 61`

**ตัวอย่างใน ShopLab**

| Requirement | ค่าที่ต้องทดสอบ |
|---|---|
| REQ-REG-07 อายุ 18–60 | 17 (อีก 1 วันครบ 18), 18 วันนี้, 60, 61 วันนี้ |
| REQ-PRC-03 ส่งฟรีเมื่อ ≥ 1,000 | 999, **1000**, 1001 (สินค้า BOOK-002, ELEC-003, BOOK-001 ถูกตั้งราคาไว้ให้แล้ว) |
| REQ-CART-01 จำนวน 1–10 | 0, 1, 10, 11 |
| REQ-PRC-02 BIG500 ≥ 3,000 | 2,999 → ไม่ลด, 3,000 → ลด |
| REQ-ORD-04 COD ≤ 5,000 | total 5,000.00 / 5,000.01 |

> 💡 สังเกต: BVA ของ "อายุ" ขึ้นกับ **วันที่ทดสอบ** → test data ต้องคำนวณแบบ dynamic (`birthDateForAge()` ใน `tests/playwright/src/data/testData.ts`) — ห้าม hard-code วันเกิด

## 📖 4. Decision Table Testing

ใช้เมื่อผลลัพธ์ขึ้นกับ **หลายเงื่อนไขร่วมกัน** — ป้องกันการลืม combination

**ขั้นตอน**
1. ระบุ **conditions** (เงื่อนไข) และ **actions** (ผลลัพธ์)
2. สร้างตาราง 2ⁿ คอลัมน์ (n = จำนวนเงื่อนไข boolean)
3. **ยุบ (collapse)** คอลัมน์ที่ผลลัพธ์เหมือนกันและเงื่อนไขบางตัว "ไม่มีผล" (–)
4. แต่ละคอลัมน์ = 1 test case

**ตัวอย่าง: ค่าส่ง (REQ-PRC-03/04 + FREESHIP)**

| Conditions | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Express? | Y | N | N | N |
| ใช้ FREESHIP? | – | Y | N | N |
| (Subtotal − Discount) ≥ 1000? | – | – | Y | N |
| **Action: ค่าส่ง** | **120** | **0** | **0** | **50** |

ตารางเต็ม (รวมคูปองทุกแบบ) อยู่ใน [REQUIREMENTS.md](../../practice-app/REQUIREMENTS.md#decision-table-ตัวอย่างสำหรับ-module-02) และถูก automate เป็น data-driven test ใน:
- Playwright: `tests/playwright/tests/ui/cart-pricing.spec.ts` (`DECISION_TABLE`)
- Robot: `tests/robot/tests/ui/03_cart_pricing.robot` (`Test Template`)

## 📖 5. State Transition Testing

ใช้กับระบบที่มี "สถานะ" เช่น order, บัญชีผู้ใช้, workflow อนุมัติ

**Order (REQ-ORD-05)**
```
            pay(admin)            ship              deliver
 [PENDING] ───────────▶ [PAID] ─────────▶ [SHIPPED] ─────────▶ [DELIVERED]
     │  ▲ (COD)            │ (card: สร้างเป็น PAID ทันที)
     │ cancel              │ cancel
     ▼                     ▼
 [CANCELLED] ◀─────────────┘
```

**State table** — ช่องว่าง = invalid transition (ต้องได้ 409)

| From \ To | PENDING | PAID | SHIPPED | DELIVERED | CANCELLED |
|---|---|---|---|---|---|
| PENDING | – | ✅ | ❌ | ❌ | ✅ |
| PAID | ❌ | – | ✅ | ❌ | ✅ |
| SHIPPED | ❌ | ❌ | – | ✅ | ❌ |
| DELIVERED | ❌ | ❌ | ❌ | – | ❌ |
| CANCELLED | ❌ | ❌ | ❌ | ❌ | – |

ระดับความครอบคลุม 3 เกณฑ์ตาม CTFL v4.0.1 §4.2.4 จากอ่อนไปเข้ม (REF-097): **all states** (ผ่านทุกสถานะ) → **valid transitions** หรือ **0-switch** (ทุก transition ที่ valid) → **all transitions** (ทุก valid + ลองทุก invalid โดยลอง invalid ทีละตัวต่อ test case)

**1-switch** (ทุกคู่ transition ต่อกัน) เป็นเนื้อหาที่เกินระดับ Foundation
ดู automation: `order state machine rejects invalid transitions` ใน `tests/playwright/tests/api/cart-orders.api.spec.ts`

**สถานะบัญชีผู้ใช้ (REQ-AUTH-05):** active → (ผิด 5 ครั้ง) → locked → (admin unlock) → active

## 📖 6. Pairwise (All-pairs) Testing

เมื่อมีหลายพารามิเตอร์ จำนวน combination ระเบิด เช่น
Browser(3) × Language(2) × Payment(2) × Shipping(2) × Coupon(4) = **96 cases**

งานวิจัยของ NIST (Kuhn, Wallace & Gallo, IEEE TSE 2004) พบว่า failure ส่วนใหญ่เกิดจาก **ปัจจัยเดียวหรือสองปัจจัย** ยิ่งต้องใช้หลายปัจจัยร่วมกันยิ่งพบน้อยลง และเกือบทั้งหมดเกี่ยวข้องกับไม่เกิน 6 ปัจจัย (ตัวเลข "ส่วนใหญ่" ที่แน่นอนขึ้นกับชุดข้อมูลที่ศึกษา) → ใช้ pairwise ครอบคลุมทุก "คู่" ได้ด้วย case จำนวนน้อยมาก — ตัวอย่างข้างบน (96 combination, 66 คู่) คำนวณจริงได้ชุดทดสอบ **12–15 cases** (ขั้นต่ำเชิงทฤษฎี = 4 × 3 = 12 จากสองพารามิเตอร์ที่มีจำนวนค่ามากที่สุด)

เครื่องมือ: [PICT (Microsoft)](https://github.com/microsoft/pict), allpairspy (Python), pairwise.org

```text
# pict model (shoplab.txt)
Browser:  Chromium, Firefox, WebKit
Language: EN, TH
Payment:  card, cod
Shipping: standard, express
Coupon:   none, SAVE10, BIG500, FREESHIP
```

## 📖 7. Experience-based Techniques

- **Error guessing** — checklist จากประสบการณ์: ค่าว่าง, ช่องว่างหน้า/หลัง, ภาษาไทย/emoji, ทศนิยม, ค่าลบ, ข้อความยาวมาก, double-click, back button, refresh ระหว่าง checkout, เปิด 2 แท็บ, session หมดอายุ, timezone, เลขทศนิยมปัดเศษ
- **Exploratory testing** — เรียน + ออกแบบ + รัน พร้อมกัน แบบมี **charter** และ **time-box**
  ```
  Charter: Explore  <พื้นที่>   with  <ทรัพยากร/เทคนิค>   to discover  <ข้อมูล/ความเสี่ยง>
  เช่น     Explore  coupons     with  ค่าแปลกๆ + 2 tabs    to discover  การใช้คูปองซ้อน/ผิดเงื่อนไข
  ```
- **Checklist-based** — เช่น checklist ฟอร์ม, checklist accessibility

## 📖 8. จาก test condition สู่ test case ที่ automate ได้

สามคำนี้มักใช้ปนกัน (REF-097 §1.4.1)

| คำ | ตอบว่า | ตัวอย่าง |
|---|---|---|
| **Test condition** | ทดสอบอะไร | ค่าส่งเมื่อยอดหลังหักส่วนลดเท่ากับ 1,000 พอดี |
| **Test case** | ทดสอบอย่างไร: ข้อมูล ขั้นตอน ผลที่คาดหวัง | TC-PRC-004 ข้างล่าง |
| **Test procedure** | รัน test case ไหนก่อนหลัง | สมัคร → login → TC-PRC-004 → TC-PRC-005 |

"Test scenario" เป็นคำที่หลายทีมใช้เรียกเส้นทางการใช้งานที่ครอบหลาย test case ให้ตกลงความหมายกันในทีมก่อน

Test case ที่ดีต้อง **ชัดเจน, ทำซ้ำได้, ตรวจสอบได้, อิสระต่อกัน**

```
ID:            TC-PRC-004
Requirement:   REQ-PRC-02, REQ-PRC-03, REQ-PRC-05
Title:         SAVE10 ทำให้ยอดต่ำกว่าเกณฑ์ส่งฟรี → เก็บค่าส่ง และคิด VAT หลังหักส่วนลด
Precondition:  ผู้ใช้ใหม่ login แล้ว, ตะกร้าว่าง
Test data:     ELEC-003 (1,000 ฿) × 1, coupon SAVE10, standard
Steps:         1. เพิ่ม ELEC-003 ลงตะกร้า  2. เปิด /cart  3. ใส่ SAVE10 → Apply
Expected:      Discount 100.00 · Shipping 50.00 · VAT 66.50 · Total 1,016.50
               ข้อความ "Coupon SAVE10 applied"
Priority:      High          Automation: Yes (UI + API)
```

## 📖 9. Use case testing

Use case เล่าว่าผู้ใช้ทำงานหนึ่งให้เสร็จอย่างไร มีทางหลัก ทางเลือก และทางที่ผิดพลาด ออกแบบ **อย่างน้อยหนึ่ง test ต่อหนึ่งทาง** (เกณฑ์ของหลักสูตร)

| ทาง | Use case "สั่งซื้อสินค้า" | Test |
|---|---|---|
| หลัก (basic) | ใส่ตะกร้า → ที่อยู่ → จ่ายด้วยบัตร → ได้เลข order | สั่งซื้อสำเร็จ |
| เลือกอื่น (alternative) | เลือกเก็บเงินปลายทางแทนบัตร | สั่งซื้อแบบ COD |
| ผิดพลาด (exceptional) | บัตรถูกปฏิเสธ | ไม่มี order และของยังอยู่ในตะกร้า |

เหมาะกับงานที่ข้ามหลายหน้า แต่ไม่ครอบคลุมค่าขอบ จึงใช้คู่กับ BVA และ decision table · เทคนิคนี้มาจาก CTFL รุ่น 2018 (REF-225 §4.2.5) รุ่นปัจจุบันตัดออกแล้ว

## 📖 10. White-box: statement coverage และ branch coverage

Black-box ถามว่า "ทดสอบครบตาม requirement ไหม" ส่วน white-box ถามว่า "**โค้ดส่วนไหนยังไม่เคยถูกรันเลย**" (REF-097 §4.3)

| วัดอะไร | สูตร |
|---|---|
| **Statement coverage** | คำสั่งที่ถูกรัน ÷ คำสั่งทั้งหมด |
| **Branch coverage** | ทางแยกที่ถูกรัน ÷ ทางแยกทั้งหมด (`if` หนึ่งตัวมี 2 ทาง: จริงกับเท็จ) |

### ตัวอย่าง: ค่าส่ง

```js
function shippingFee(afterDiscount) {
  let fee = 50;
  if (afterDiscount >= 1000) {
    fee = 0;
  }
  return fee;
}
```

| ชุด test | Statement | Branch | เหตุผล |
|---|---|---|---|
| `1200` | 4/4 = **100%** | 1/2 = **50%** | ไม่เคยลองตอนที่ `if` เป็นเท็จ |
| `1200`, `999` | 4/4 = 100% | 2/2 = **100%** | ผ่านทั้งสองทาง |

- ได้ branch 100% แปลว่าได้ statement 100% เสมอ แต่กลับกันไม่จริง
- **แต่ชุดที่สองยังไม่พอ** ถ้าเปลี่ยน `>=` เป็น `>` test ทั้งสองตัวยังผ่าน และ coverage ยังเป็น 100% ต้องมีค่า `1000` จาก BVA จึงจะจับบั๊กนี้ได้

### Coverage บอกอะไรและไม่บอกอะไร

| ✅ บอก | ❌ ไม่บอก |
|---|---|
| โค้ดตรงไหนยังไม่มี test รันผ่านเลย | test ตรวจผลลัพธ์ถูกหรือไม่ |
| ทางแยกไหนถูกลืม แม้ requirement ไม่ได้เขียนไว้ | requirement ที่ dev **ลืมเขียนโค้ด** เพราะไม่มีโค้ดให้วัด |
| | บั๊กที่เกิดกับข้อมูลบางค่า เช่น ค่าขอบ |

**วัดจริงกับ `practice-app/src/pricing.js`** (nyc 18, Node.js 22):

| ชุด test | Statement | จับบั๊ก BUG-01, 02, 07 ได้ |
|---|---|---|
| `pricing.test.js` ของจริง | 95.65% | 3 จาก 3 |
| test ที่เรียกทุกฟังก์ชันแต่**ไม่มี assertion** | **97.82%** | **0 จาก 3** |

ชุดที่ตัวเลขสูงกว่ากลับจับบั๊กไม่ได้เลย Martin Fowler จึงแนะนำให้ใช้ coverage **หาโค้ดที่ยังไม่ถูกทดสอบ** อย่าใช้เป็นคะแนนวัดว่า test ดีแค่ไหน (REF-233)

### ระวัง: เครื่องมือนับไม่เหมือนกัน

รันด้วย `1200` ค่าเดียวกับตัวอย่างข้างบน (วัดจริง)

| เครื่องมือ | Statement | Line | Branch |
|---|---|---|---|
| `nyc` (Istanbul) | 100% | 100% | **50%** |
| `node --test --experimental-test-coverage` | ไม่รายงาน | 100% | **100%** |

ตัวที่มากับ Node.js ไม่ต้องติดตั้ง แต่ยังเป็น experimental (REF-232) และในตัวอย่างนี้ไม่บอกว่าทาง "เท็จ" ยังไม่ถูกรัน คอร์สนี้จึงใช้ `nyc` · **Line coverage ก็ไม่ใช่ statement coverage**: `if (!x) throw …` ที่เขียนบรรทัดเดียวนับว่าบรรทัดนั้นถูกรันแล้ว แม้ `throw` ไม่เคยทำงาน · เทียบตัวเลขได้เฉพาะที่วัดด้วยเครื่องมือเดียวกัน

---

## 🧪 Lab 02.1 — EP + BVA ฟอร์มสมัครสมาชิก (60 นาที)
ออกแบบ test conditions สำหรับ REQ-REG-01 ถึง REQ-REG-07 ด้วย EP และ BVA
**ส่ง:** ตาราง (field / partition / ค่าตัวแทน / คาดหวัง) ≥ 30 แถว
**เกณฑ์ผ่าน:** ครอบคลุมทุก field, มี BVA ของ username length (3/4/20/21), password length (7/8/64/65), age (17/18/60/61)

## 🧪 Lab 02.2 — Decision table ของราคา (60 นาที)
สร้าง decision table เต็มของ REQ-PRC (คูปอง 5 แบบ × shipping 2 แบบ × threshold) แล้วยุบให้เหลือน้อยที่สุด
**เกณฑ์ผ่าน:** ทุก rule มีค่าคาดหวัง subtotal/discount/shipping/VAT/total ที่คำนวณถูก — ตรวจกับ `POST /api/cart/quote`

## 🧪 Lab 02.3 — State transition ของ order (45 นาที)
วาด diagram, ทำ state table, เขียน test cases 0-switch + invalid transitions ทั้งหมด แล้วทดสอบด้วย Postman/curl ตาม `/api-docs`

## 🧪 Lab 02.4 — Exploratory session (45 นาที, Bug Mode ON)
ใช้ charter 2 ข้อที่เขียนเอง จด session notes (เวลา, สิ่งที่ทำ, บั๊ก, คำถาม)
**เกณฑ์ผ่าน:** พบบั๊กใน Bug Mode ≥ 4 ตัว พร้อมระบุ requirement ที่ถูกละเมิด

## 🧪 Lab 02.5 — วัด coverage แล้วตัดสินใจว่าจะเพิ่ม test ตรงไหน (60 นาที)
ไม่ต้องเขียนโค้ดเอง แค่เติมช่องว่าง · ต้องต่ออินเทอร์เน็ตเพื่อให้ `npx` ดาวน์โหลด `nyc` ครั้งแรก (คำเตือนเรื่อง deprecated ตอนดาวน์โหลดไม่เป็นปัญหา)

1. เข้าโฟลเดอร์ แล้ววัด coverage ของ unit test ที่มีอยู่
   ```bash
   cd practice-app
   npx --yes nyc@18 --reporter=text node --test test/pricing.test.js
   ```
   จดแถว `pricing.js`: `% Stmts`, `% Branch` และ `Uncovered Line #s`
2. เปิด `src/pricing.js` ไปที่บรรทัด 19 และ 31 แล้วตอบว่า **ต้องส่งอะไรเข้าไป** บรรทัดนั้นจึงจะทำงานครบ
3. สร้างไฟล์ `test/coverage-lab.test.js` แล้วเติมช่อง `____` ให้ถูก
   ```js
   const test = require('node:test');
   const assert = require('node:assert/strict');
   const { quote } = require('../src/pricing');

   const SAVE10 = { code: 'SAVE10', type: 'percent', value: 10, max_discount: 500, active: 1 };

   test('inactive coupon is rejected', () => {
     const q = quote([{ price: 100, qty: 1 }], { coupon: { ...SAVE10, active: ____ } });
     assert.equal(q.couponError, '____');
   });

   test('unknown shipping method is an error', () => {
     assert.throws(() => quote([{ price: 100, qty: 1 }], { shippingMethod: '____' }), /____/);
   });
   ```
4. วัดใหม่โดยใส่ทั้งสองไฟล์ต่อท้ายคำสั่ง statement ต้องเป็น **100%** แต่ branch ยังไม่ครบ
5. ดูบรรทัดที่เหลือ แล้วเขียนตัดสินใจทีละบรรทัดว่า **ควรเพิ่ม test หรือไม่ เพราะอะไร** โดยอ้าง REQ-PRC ถ้ามี
6. ลบบรรทัด `assert.equal` ใน test แรกออกชั่วคราว แล้ววัดอีกครั้ง ตัวเลขเปลี่ยนไหม แปลว่าอะไร (เสร็จแล้วใส่คืน)

**เกณฑ์ผ่าน:** statement ของ `pricing.js` = 100% และ test ผ่านทั้งหมด · มีเหตุผลของทุกบรรทัดที่เหลือในข้อ 5 · อธิบายข้อ 6 ได้ใน 2 ประโยค

---

## ✅ Check Your Understanding
1. ช่อง "จำนวน" รับ 1–10 — ค่า 2-value BVA มีอะไรบ้าง?
2. เงื่อนไข boolean 4 ตัว decision table เต็มมีกี่คอลัมน์?
3. ทำไมไม่ควรรวม invalid partition หลายตัวใน test case เดียว?
4. Order สถานะ SHIPPED ลูกค้ากด cancel ควรได้ผลอย่างไร? ใช้เทคนิคใดค้นหา case นี้?
5. ระบบมีพารามิเตอร์ 6 ตัว ตัวละ 3 ค่า ต้องการลดจำนวน case — ใช้เทคนิคใด?
6. ทำไม test อายุ 18 ปีห้ามใช้วันเกิดแบบ hard-code `2008-01-01`?
7. โค้ดมี `if` หนึ่งตัวที่ไม่มี `else` และมี test เดียวที่ทำให้เงื่อนไขเป็นจริง statement coverage และ branch coverage เป็นเท่าไร?
8. Coverage 100% แต่ผู้ใช้ยังเจอบั๊ก เป็นไปได้อย่างไร? ตอบ 2 เหตุผล

<details><summary>เฉลย</summary>

1. 0, 1, 10, 11
2. 2⁴ = 16 คอลัมน์ (ก่อนยุบ)
3. ถ้า fail จะไม่รู้ว่าเกิดจาก input ตัวไหน และ input ตัวแรกที่ invalid อาจ "บัง" (mask) การตรวจตัวอื่น
4. ต้องถูกปฏิเสธ (409 INVALID_TRANSITION) — State transition testing (invalid transition)
5. Pairwise / combinatorial testing (เช่น PICT)
6. เพราะอายุเปลี่ยนตามวันที่รัน test — test จะเริ่ม fail เองเมื่อเวลาผ่านไป (time bomb) ต้องคำนวณจาก "วันนี้"
7. Statement 100% (ทุกคำสั่งถูกรัน) แต่ branch 50% เพราะทางที่เงื่อนไขเป็นเท็จยังไม่ถูกลอง
8. ตอบ 2 ข้อจาก: test ไม่มี assertion หรือตรวจผิด · บั๊กเกิดเฉพาะบางค่า เช่น ค่าขอบ · dev ลืมเขียน requirement ข้อนั้น จึงไม่มีโค้ดให้วัด
</details>

## 📋 Skills Checklist
- [ ] ใช้ EP/BVA กับ field ตัวเลข ข้อความ วันที่ ได้
- [ ] สร้างและยุบ decision table ได้
- [ ] วาด state diagram + state table และหา invalid transitions ได้
- [ ] เขียน exploratory charter และ session notes ได้
- [ ] วัด statement และ branch coverage และบอกได้ว่าบรรทัดที่เหลือควรมี test หรือไม่
- [ ] เขียน test case ที่มี precondition, data, expected ชัดเจนพอจะ automate

## 🚀 Real-world Notes
- เขียน decision table **ร่วมกับ BA/PO** — มักพบว่า requirement ไม่ครบ (เช่น "ใช้ FREESHIP กับ express ได้ไหม?") นี่คือ shift-left ที่มีค่ามาก
- เก็บ decision table เป็น **data file** (CSV/JSON) แล้วให้ automation อ่าน → BA แก้ตาราง test ก็อัปเดตตาม
- อย่าทดสอบทุกอย่างผ่าน UI — BVA ของ field ควรทดสอบที่ API/unit level (เร็วกว่ามาก — ดูเวลาต่อ test ในตาราง pyramid ของ M04) แล้วเก็บ UI ไว้ 1–2 case
- ถ้าหัวหน้าตั้งเป้า "coverage ต้อง 90%" ให้เสนอดูคู่กับจำนวนบั๊กที่ test จับได้ (M20 §3) เพราะตัวเลข coverage เพิ่มได้โดยไม่ต้องตรวจอะไรเลย

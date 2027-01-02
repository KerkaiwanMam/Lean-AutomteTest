# M04 — Agile, DevOps & the Test Pyramid

> **Level 1 · Foundations** · ⏱ 5 ชม. · Prerequisite: M01–M03

## 🎯 Learning Objectives
1. อธิบายบทบาท tester ใน Scrum/Kanban และกิจกรรม **3 Amigos**
2. เขียน **acceptance criteria** ได้ทั้งแบบรายการกฎและแบบ Given/When/Then (BDD)
3. อธิบาย **Test Pyramid / Testing Trophy** และวาง test ให้ถูกชั้น
4. อธิบาย **Shift-left / Shift-right** และ **Continuous Testing** ใน DevOps
5. ใช้ **Agile Testing Quadrants** วางแผนประเภทการทดสอบ
6. แยก **TDD, ATDD และ BDD** และใช้ ATDD ออกแบบ test ก่อนเขียนโค้ด
7. ใช้ **retrospective** ปรับปรุงงานทดสอบของทีม

---

## 📖 1. Tester ใน Agile
- ทีมรับผิดชอบคุณภาพ **ร่วมกัน** — tester คือ "quality coach" ไม่ใช่ "ด่านสุดท้าย"
- งานทดสอบเกิด **ใน sprint เดียวกับการพัฒนา** (ไม่มี "testing sprint")
- **Definition of Done (DoD)** ควรมี: acceptance criteria ผ่าน, automated tests เขียนแล้วและผ่านใน CI, ไม่มีบั๊ก High ค้าง

### 3 Amigos (Business + Dev + Test)
คุย user story ก่อนเริ่มพัฒนา เพื่อหา **ตัวอย่างที่ชัดเจน** (Specification by Example)

**User story:** *As a customer I want to use a coupon so that I pay less*
คำถามที่ tester ควรถาม: คูปองใช้ซ้อนได้ไหม? ตัวพิมพ์เล็กได้ไหม? หมดอายุเวลาไหน (timezone)? ลดเกินยอดสินค้าได้ไหม? ส่วนลดคิดก่อนหรือหลัง VAT? ค่าส่งฟรีคิดจากยอดก่อนหรือหลังส่วนลด?

### Retrospective — ปรับวิธีทำงานทุกรอบ (REF-097 §2.1.6)

ประชุมหลังจบ sprint หรือ release ทั้งทีมตอบ 3 คำถาม: อะไรดีควรเก็บไว้ · อะไรไม่ดีควรแก้ · จะทำให้เกิดขึ้นจริงอย่างไร

| Tester เอาอะไรเข้าประชุม | สิ่งที่ทีมอาจตกลงกัน |
|---|---|
| บั๊ก 4 จาก 6 ตัวเกิดจาก requirement ไม่ชัด | review acceptance criteria ก่อนเริ่มทุก story |
| Test แดงเพราะข้อมูลชนกัน 5 ครั้ง | สร้างผู้ใช้ใหม่ต่อ test |
| รอ environment รวม 2 วัน | dev เตรียม Docker image ให้ |

จดเป็นงานที่มี **คนทำและวันเสร็จ** แล้วเปิดดูใน retro ครั้งหน้า ถ้าไม่ติดตาม ปัญหาเดิมจะกลับมา

## 📖 2. BDD และ Gherkin

### Acceptance criteria เขียนได้สองแบบ (REF-097 §4.5.2)

| แบบ | หน้าตา | เหมาะกับ |
|---|---|---|
| **รายการกฎ** (Rule-oriented) | ข้อๆ หรือตาราง input → output | กฎคำนวณ ค่าขอบ ข้อจำกัดของ field |
| **เหตุการณ์** (Scenario-oriented) | Given / When / Then | ลำดับการใช้งานที่ผู้ใช้เห็น |

กฎเดียวกันของคูปอง SAVE10 เขียนแบบรายการกฎได้ว่า

| Subtotal | ส่วนลดที่คาดหวัง | กฎ |
|---|---|---|
| 1,000 | 100 | ลด 10% |
| 5,000 | 500 | เท่ากับเพดานพอดี |
| 9,000 | 500 | ไม่เกินเพดาน 500 |

ใช้สองแบบใน story เดียวกันได้ ขอแค่ชัดและตีความได้แบบเดียว แบบเหตุการณ์เขียนดังนี้

```gherkin
Feature: Coupons

  Scenario: Percentage coupon is capped
    Given a customer has a "27-inch 4K Monitor" (12,900 THB) in the cart
    When the customer applies coupon "SAVE10"
    Then the discount is 500.00 THB
    And the message "Coupon SAVE10 applied" is shown

  Scenario Outline: Free shipping threshold uses the discounted subtotal
    Given a cart with subtotal <subtotal> THB
    When the customer applies coupon "<coupon>"
    Then shipping is <shipping> THB
    Examples:
      | subtotal | coupon | shipping |
      | 1000     | none   | 0        |
      | 1000     | SAVE10 | 50       |
```
- BDD = **การสื่อสาร** ก่อน, เครื่องมือ (Cucumber, Behave, Robot Given/When/Then, playwright-bdd) ทีหลัง
- ดูตัวอย่าง Robot: `tests/robot/tests/ui/04_checkout_bdd.robot`
- ⚠️ อย่าเขียน Gherkin เป็น "click นี่ กรอกนั่น" (imperative) — เขียนเป็น **พฤติกรรมทางธุรกิจ** (declarative)

## 📖 3. Test Pyramid

```
            ▲  น้อย · ช้า · แพง · เปราะ
           ╱ ╲        UI / E2E  (5–10%)      tests/playwright/tests/ui
          ╱───╲
         ╱     ╲      Service / API / Integration (20–30%)   tests/*/api, db
        ╱───────╲
       ╱         ╲    Unit / Component (60–70%)   practice-app/test
      ╱───────────╲   มาก · เร็ว · ถูก · เสถียร
```

> สัดส่วน % ในภาพเป็นเพียงแนวทางคร่าวๆ ที่นิยมใช้ — ต้นแบบ (Mike Cohn, *Succeeding with Agile*, 2009) และ Martin Fowler ไม่ได้กำหนดตัวเลข บอกเพียงว่าควรมี test ชั้นล่าง "มากกว่ามาก" ชั้นบน

| ชั้น | ShopLab ตัวอย่าง | เวลา/test |
|---|---|---|
| Unit | `pricing.test.js` 12 tests | ~1 ms |
| API | `products.api.spec.ts` | ~10–50 ms |
| UI | `checkout.spec.ts` | ~1–3 s |

**Anti-pattern: Ice-cream cone** — มี UI test เยอะ, unit test น้อย → ช้า เปราะ ดูแลยาก
**Testing Trophy** (Kent C. Dodds) — เน้น integration มากกว่า สำหรับ frontend: static → unit → **integration** → e2e

> 💡 กฎง่ายๆ: **ทดสอบแต่ละ business rule ที่ชั้นต่ำสุดที่ทำได้** แล้วใช้ UI test เพื่อยืนยันว่า "ส่วนต่างๆ ต่อกันถูก" เท่านั้น

## 📖 4. Agile Testing Quadrants (Brian Marick / Crispin & Gregory)

| | Supporting the team | Critiquing the product |
|---|---|---|
| **Business-facing** | Q2: Functional tests, story tests, BDD, prototypes *(auto + manual)* | Q3: Exploratory, usability, UAT, A/B *(manual)* |
| **Technology-facing** | Q1: Unit, component tests *(automated)* | Q4: Performance, security, load, a11y *(tools)* |

## 📖 5. DevOps & Continuous Testing
```
 Plan → Code → Build → Test → Release → Deploy → Operate → Monitor
          ▲ lint, unit   ▲ API, UI, contract    ▲ smoke   ▲ synthetic monitoring, logs
     shift-left ◀──────────────────────────────────────▶ shift-right
```
- **Shift-left:** ทดสอบเร็วขึ้น — review requirement, unit test, API test ใน PR
- **Shift-right:** ทดสอบ/สังเกตใน production — feature flags, canary release, monitoring, synthetic tests
- **Quality gates:** PR merge ไม่ได้ถ้า test fail / coverage ลด / มี vulnerability ร้ายแรง
- **DORA metrics** (ปัจจุบันมี 5 ตัว 2 กลุ่ม): *Throughput* — change lead time, deployment frequency, failed deployment recovery time (ชื่อเดิม "time to restore service") · *Instability* — change failure rate, deployment rework rate (ตัวที่เพิ่มใหม่) — automation ช่วยได้ทุกตัว

## 📖 6. เขียน test ก่อนโค้ด: TDD, ATDD, BDD

ทั้งสามแบบกำหนด test **ก่อน** เขียนโค้ด ต่างกันที่ใครเขียนและเขียนเรื่องอะไร (REF-097 §2.1.3)

| | TDD | ATDD | BDD |
|---|---|---|---|
| เริ่มจาก | พฤติกรรมเล็กๆ ของโค้ด | Acceptance criteria | พฤติกรรมที่ผู้ใช้เห็น |
| ใครเขียน | Developer | ลูกค้าหรือ PO, developer และ tester ร่วมกัน | ทั้งทีม |
| เขียนเป็น | Unit test | ตัวอย่างหรือ test case ที่คนธุรกิจอ่านได้ | Given / When / Then |
| ตอบว่า | โค้ดทำถูกไหม | สร้างสิ่งที่ตกลงกันไหม | เราเข้าใจพฤติกรรมตรงกันไหม |

### TDD: Red → Green → Refactor (REF-234)

เขียนรายการ test ที่ต้องมีก่อน แล้ววนทีละข้อ: **Red** เขียน test ให้ล้ม → **Green** เขียนโค้ดให้ผ่าน → **Refactor** จัดโค้ดให้สะอาดโดย test ยังเขียว

ตัวอย่าง: แต้มสะสม "ทุก 100 บาทได้ 1 แต้ม ปัดลง · สมาชิก gold ได้ 2 เท่า" (รันจริงทุกขั้นแล้ว)

| รอบ | 🔴 Test ที่เพิ่ม | 🟢 โค้ดที่ทำให้ผ่าน |
|---|---|---|
| 1 | `points(100)` ได้ 1 | `() => 1` (ผ่านแล้ว แม้ดูโกง) |
| 2 | `points(199)` ได้ 1 และ `points(200)` ได้ 2 | `(total) => Math.floor(total / 100)` |
| 3 | `points(250, { gold: true })` ได้ 4 | คูณ 2 เมื่อเป็น gold |
| Refactor | ไม่เพิ่ม test | ตั้งชื่อค่าคงที่ `BAHT_PER_POINT` แล้วรัน test ซ้ำ |

- รอบที่ 1 บังคับให้มี test ที่ 2: โค้ดโกงได้ แปลว่า test ยังไม่พอ
- ขั้นที่คนข้ามบ่อยที่สุดคือ **refactor** (REF-234)
- Tester ช่วย TDD ได้โดยเสนอรายการ test เช่น ค่าขอบ 99, 100, 199, 200 จาก BVA

### ATDD: ตกลงกันด้วยตัวอย่าง (REF-097 §4.5.3)

1. **Specification workshop** — PO, dev และ tester อ่าน story ด้วยกัน แก้ส่วนที่ไม่ชัด และตกลง acceptance criteria
2. **เขียน test case จาก criteria** ตามลำดับ: กรณีสำเร็จ → กรณีผิดพลาด → คุณภาพอื่น เช่น ความเร็ว
3. **Dev เขียนโค้ดให้ test ผ่าน** ถ้าเขียนในรูปแบบที่เครื่องมืออ่านได้ test จะกลายเป็น requirement ที่รันได้

**กฎ 3 ข้อ:** ครอบคลุมทุก criteria · ไม่เกินขอบเขตของ story · ไม่มีสอง test ที่ตรวจเรื่องเดียวกัน

---

## 🧪 Lab 04.1 — 3 Amigos role-play (45 นาที, กลุ่ม 3 คน)
สำหรับ user story "สั่งซื้อแบบเก็บเงินปลายทาง (COD)" — แบ่งบท PO/Dev/Tester หาคำถาม ≥ 8 ข้อ แล้วเขียน acceptance criteria แบบ Gherkin ≥ 4 scenarios (เทียบกับ REQ-ORD-04/05)

## 🧪 Lab 04.2 — จัดชั้น pyramid (30 นาที)
รายการต่อไปนี้ควรทดสอบชั้นไหน (unit/API/UI) — อธิบายเหตุผล:
(a) VAT ปัดเศษ 2 ตำแหน่ง (b) ปุ่ม Add to cart disabled เมื่อหมด (c) IDOR order ของคนอื่น (d) BVA อายุ 17/18/60/61 (e) user flow ซื้อของครบวงจร (f) export CSV มี BOM (g) tab ของ admin ใช้ลูกศรได้

## 🧪 Lab 04.3 — วิเคราะห์ reference framework (30 นาที)
นับจำนวน test แต่ละชั้นใน repo นี้ (`practice-app/test`, `tests/playwright/tests/api`, `tests/playwright/tests/ui`, `tests/robot`) — เป็น pyramid หรือไม่? เสนอการปรับ 3 ข้อ

## 🧪 Lab 04.4 — ATDD: เขียน acceptance test ก่อนมีโค้ด (60 นาที)
Story: *"As a member, I want to earn points when I buy, so that I can get a discount later"* — ข้อมูลจาก PO มีแค่นี้: ทุก 100 บาทได้ 1 แต้ม · gold ได้ 2 เท่า · ยกเลิก order แล้วแต้มหาย

1. เขียนคำถามถึง PO ≥ 5 ข้อ (เช่น คิดแต้มจากยอดก่อนหรือหลังส่วนลด) แล้ว**สมมติคำตอบ**และจดไว้
2. เขียน acceptance criteria **ทั้งสองแบบ**: ตารางกฎ ≥ 5 แถวที่มีค่าขอบ และ Given/When/Then 2 scenarios
3. เขียน acceptance test 6–8 ตัวตามลำดับ สำเร็จ → ผิดพลาด → คุณภาพอื่น
4. ตรวจกับกฎ 3 ข้อใน §6 แล้วลบหรือเพิ่มให้ผ่าน
5. **(ส่วนเสริม ทำหลัง M08)** เขียนฟังก์ชัน `points` ด้วย TDD ตามตารางใน §6 และ commit ทุกครั้งที่เขียว

**เกณฑ์ผ่าน:** ทุก criteria มี test และทุก test ชี้กลับไปที่ criteria ได้ · มีกรณีผิดพลาด ≥ 2 · คนที่ไม่ใช่ dev อ่านแล้วบอกผลที่คาดหวังได้

---

## ✅ Check Your Understanding
1. ทำไม UI test ควรมีจำนวนน้อยที่สุดใน pyramid?
2. "Given I click the login button, When I type admin in field #username…" ผิดหลัก BDD อย่างไร?
3. Performance test อยู่ quadrant ไหน?
4. ยกตัวอย่าง shift-right testing 2 อย่าง
5. ใครรับผิดชอบคุณภาพในทีม Scrum?
6. TDD กับ ATDD ต่างกันอย่างไร?
7. กฎ "อายุ 18–60 สมัครได้" ควรเขียน acceptance criteria แบบรายการกฎหรือแบบ Given/When/Then เพราะอะไร?
8. ทีมทำ retrospective ทุก sprint แต่ปัญหาเดิมกลับมาทุกครั้ง น่าจะขาดอะไร?

<details><summary>เฉลย</summary>

1. ช้า, แพงในการดูแล, เปราะ (UI เปลี่ยนบ่อย), debug ยาก — ให้ feedback ช้า
2. เป็น imperative/UI-level — ควรเขียนเป็นพฤติกรรม เช่น "Given a registered customer, When they log in, Then they see their account"
3. Q4 (Technology-facing, critiquing the product)
4. Canary/feature-flag release + monitoring, synthetic monitoring (รัน smoke test กับ production เป็นระยะ), A/B testing, chaos engineering
5. ทั้งทีม (whole-team approach) — tester ช่วยนำและให้ความรู้
6. TDD: developer เขียน unit test ก่อนโค้ดเพื่อชี้นำการเขียนโค้ด · ATDD: หลายบทบาทเขียน test จาก acceptance criteria ก่อนพัฒนา เพื่อให้สร้างสิ่งที่ตกลงกัน
7. แบบรายการกฎ เพราะเป็นกฎของค่า ตารางที่มี 17, 18, 60, 61 สั้นและเห็นค่าขอบครบกว่า
8. ขาดการติดตาม: สิ่งที่ตกลงกันไม่มีคนรับผิดชอบหรือวันเสร็จ และไม่ได้เปิดดูใน retro ครั้งถัดไป
</details>

## 📋 Skills Checklist
- [ ] เขียน acceptance criteria แบบ Given/When/Then ที่เป็น declarative
- [ ] เขียน acceptance criteria แบบตารางกฎ และเลือกได้ว่าเมื่อไรควรใช้แบบไหน
- [ ] อธิบาย TDD, ATDD และ BDD และเขียน acceptance test ก่อนมีโค้ดได้
- [ ] วาด test pyramid ของโปรเจกต์และระบุ anti-pattern ได้
- [ ] อธิบาย shift-left/right และ quality gate

## 🚀 Real-world Notes
- ถ้าทีมยังไม่มี unit test เลย **อย่าเริ่มด้วยการเขียน UI test 500 ตัว** — เริ่มจาก smoke UI 10–20 ตัว + API tests แล้วผลักดัน dev เรื่อง unit test
- เสนอให้ใส่ "automated tests merged" ใน DoD — เป็นการเปลี่ยนแปลงที่มีผลมากที่สุดต่อวัฒนธรรมคุณภาพ

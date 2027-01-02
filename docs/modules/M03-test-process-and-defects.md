# M03 — Test Process, Documentation & Defect Management

> **Level 1 · Foundations** · ⏱ 7 ชม. · Prerequisite: M01–M02 · ISTQB CTFL บทที่ 3 และ 5

## 🎯 Learning Objectives
1. เขียน **Test Plan** แบบกระชับที่ใช้ได้จริง
2. สร้าง **Requirement Traceability Matrix (RTM)**
3. เขียน **Bug Report** คุณภาพสูง แยก **Severity vs Priority** ได้
4. อธิบาย **Defect Life Cycle** และการทำงานกับ Jira/Azure DevOps
5. อ่านและรายงาน **test metrics** พื้นฐาน + เขียน Test Summary Report
6. **Review** requirement ทั้งฉบับด้วย checklist และสรุปผลให้ผู้เขียนแก้ได้
7. **ประมาณเวลา** ทดสอบและอธิบายที่มาของตัวเลขได้
8. **จัดลำดับ** test case ด้วย 3 วิธี และเลือกได้ว่าจะรันอะไรเมื่อเวลาไม่พอ

---

## 📖 1. เอกสารหลักของงานทดสอบ

| เอกสาร | ตอบคำถาม | Template |
|---|---|---|
| Test Strategy | องค์กร/ผลิตภัณฑ์ทดสอบ "อย่างไร" โดยรวม (ยาวนาน) | [test-strategy-template.md](../templates/test-strategy-template.md) |
| Test Plan | release/sprint นี้ทดสอบ อะไร ใคร เมื่อไหร่ ความเสี่ยง | [test-plan-template.md](../templates/test-plan-template.md) |
| Test Case / Scenario | ทดสอบอย่างไร ทีละขั้น | [test-case-template.md](../templates/test-case-template.md) |
| Review checklist | เอกสารนี้ชัด ครบ และทดสอบได้ไหม | [review-checklist.md](../templates/review-checklist.md) |
| Bug Report | พบปัญหาอะไร ทำซ้ำอย่างไร | [bug-report-template.md](../templates/bug-report-template.md) |
| Test Summary Report | ผลเป็นอย่างไร พร้อมปล่อยไหม | [test-summary-report-template.md](../templates/test-summary-report-template.md) |

> ในทีม Agile เอกสาร "เบา" ลง แต่ไม่หายไป — Test Plan อาจเป็นหน้า Confluence 1 หน้า, test case อาจเป็น Gherkin/automation code ที่ผูกกับ user story

## 📖 2. Test Plan ที่ใช้ได้จริง (ไม่ใช่เอกสารยาว 40 หน้า)
หัวข้อขั้นต่ำ: **Scope (in/out)** · **Approach** (level, type, manual/auto) · **Risks & mitigations** · **Environments & data** · **Entry/Exit criteria** · **Schedule & roles** · **Deliverables**

**ตัวอย่าง Exit criteria:** test case priority High ผ่าน 100% · ไม่มีบั๊ก Critical/High ค้าง · regression automation ผ่าน ≥ 98% · performance p95 < 500 ms

## 📖 3. Requirement Traceability Matrix (RTM)

| Requirement | Test cases | Automated | Status |
|---|---|---|---|
| REQ-AUTH-03 | TC-AUTH-005, TC-AUTH-006 | `auth.spec.ts` › generic error message… | ✅ Pass |
| REQ-PRC-03 | TC-PRC-001..003 | `cart-pricing.spec.ts` › R1–R3 | ✅ Pass |
| REQ-ORD-06 | TC-ORD-010 | `cart-orders.api.spec.ts` › cancel restores stock | ❌ Fail (BUG-12) |

ประโยชน์: รู้ว่า requirement ใด **ยังไม่มี test** (coverage gap) และเมื่อ requirement เปลี่ยน รู้ว่าต้องแก้ test ไหน

> 💡 ใน automation ใส่ requirement ID ลงใน **ชื่อ test หรือ tag** (`@REQ-PRC-03`, `[Tags] REQ-PRC-03`) แล้ว generate RTM จาก report อัตโนมัติ

## 📖 4. Bug Report ที่ดี

**หลัก: คนอ่านต้องทำซ้ำได้ใน 2 นาที โดยไม่ต้องถามกลับ**

```
Title:        [Cart] Standard shipping charged when subtotal is exactly 1,000 THB
Environment:  ShopLab v1.0.0 · local · Chrome 142 · Windows 11 · Bug Mode ON
Requirement:  REQ-PRC-03 (free shipping when subtotal − discount ≥ 1,000)
Severity:     Major          Priority: High
Preconditions: logged in as a new customer, empty cart
Steps:
  1. Add "USB-C Hub 7-in-1" (ELEC-003, ฿1,000) × 1 to cart
  2. Open /cart, keep "Standard" shipping
Expected:     Shipping = FREE, Total = ฿1,070.00
Actual:       Shipping = ฿50.00, Total = ฿1,123.50
Evidence:     screenshot.png, HAR / API response of POST /api/cart/quote
Notes:        999 → 50 (correct), 1001 → FREE (correct) → boundary issue (">" instead of ">=")?
```

**ข้อห้าม:** ชื่อกำกวม ("ตะกร้าพัง"), รวมหลายบั๊กใน report เดียว, ใช้อารมณ์/โทษคน, ไม่มี expected

### Severity vs Priority

| | ความหมาย | ใครกำหนด |
|---|---|---|
| **Severity** | ผลกระทบทางเทคนิคต่อระบบ (Critical/Major/Minor/Trivial) | Tester |
| **Priority** | ความเร่งด่วนในการแก้ (P1–P4) | PO/Business |

ตัวอย่าง: โลโก้บริษัทสะกดผิดบนหน้าแรก → Severity *Trivial* แต่ Priority *High* · ระบบ crash เมื่อใช้ภาษาที่ไม่มีผู้ใช้ → Severity *Critical* แต่ Priority *Low*

## 📖 5. Defect Life Cycle
```
New → Open/Triaged → In Progress → Fixed/Resolved → Ready for Retest → Verified → Closed
        │                                                  │
        ├─▶ Rejected / Not a bug / Duplicate / Won't fix    └─▶ Reopened (retest fail)
        └─▶ Deferred (แก้ release ถัดไป)
```
- ทุกบั๊กที่ "Fixed" ต้องมี **confirmation test** และควรได้ **regression test อัตโนมัติ** เพื่อไม่ให้กลับมาอีก
- **Root cause analysis (RCA)** สำหรับบั๊ก Critical — ถาม "ทำไม" 5 ครั้ง

## 📖 6. Test Metrics พื้นฐาน
| Metric | สูตร | ใช้ตอบ |
|---|---|---|
| Test execution progress | executed / planned | ทดสอบไปถึงไหน |
| Pass rate | passed / executed | คุณภาพ build ปัจจุบัน |
| Defect density | defects / size (story, KLOC) | โมดูลไหนเสี่ยง |
| Defect leakage | bugs พบใน prod / bugs ทั้งหมด | ประสิทธิภาพการทดสอบ |
| Requirement coverage | REQ ที่มี test / REQ ทั้งหมด | ช่องโหว่ |
| Automation coverage | regression cases ที่ automate / ทั้งหมด | ความคืบหน้า automation |

> ⚠️ ระวัง metric ที่ถูก "เล่นเกม" ได้ เช่น จำนวน test case หรือจำนวนบั๊กต่อคน (ดูเพิ่มเติม M20)

## 📖 7. Review requirement ให้ได้ผล

ชนิด ขั้นตอน และบทบาทของ review อยู่ใน M01 §7 หัวข้อนี้คือวิธีอ่านจริง ถาม 5 ข้อกับ **ทุกบรรทัด** (ชุดคำถามของหลักสูตร)

| ถามว่า | สัญญาณว่ามีปัญหา | ตัวอย่าง |
|---|---|---|
| **ชัดไหม** ตีความได้แบบเดียวหรือเปล่า | เร็ว, เหมาะสม, บางกรณี, ฯลฯ | "แจ้งลูกค้าทันที" — ภายในกี่วินาที ทางไหน |
| **ครบไหม** บอกกรณีผิดพลาดและค่าขอบหรือเปล่า | มีแต่กรณีที่สำเร็จ | "เก็บได้ 50 รายการ" — รายการที่ 51 เกิดอะไร |
| **ขัดกันไหม** กับข้ออื่นหรือเอกสารอื่น | ตัวเลขหรือสิทธิ์ไม่ตรงกัน | ข้อ 3 ให้ 50 แต่ข้อ 8 ให้ 100 |
| **ทดสอบได้ไหม** มีผลที่สังเกตและวัดได้หรือเปล่า | ไม่มีตัวเลขหรือผลลัพธ์ | "ใช้งานง่าย" |
| **จำเป็นไหม** บอกเหตุผลหรือเปล่า | ไม่รู้ว่าใครใช้ | "admin เห็นข้อมูลลูกค้าทุกคน" — เพื่ออะไร |

**ตัวอย่างข้อที่ขัดกัน:** "ชำระขั้นต่ำ 500 บาท" กับ "ห้ามชำระเกินยอดหนี้" อ่านแยกกันดูถูกทั้งคู่ แต่ถ้าเหลือหนี้ 300 บาท ลูกค้าจะปิดหนี้ไม่ได้เลย วิธีหาคือ **เอาค่าขอบของข้อหนึ่งไปลองกับอีกข้อ**

**เขียนสิ่งที่พบเป็นคำถาม ไม่ใช่คำตอบ** เพราะคนตัดสินคือเจ้าของ requirement

```
#      ข้อ       ประเภท    สิ่งที่สงสัย                                  คำถามถึงเจ้าของ                  ผล
R-01   PAY-02   ขัดกัน     ขั้นต่ำ 500 กับห้ามเกินยอดหนี้ เมื่อหนี้เหลือ 300   ยอดปิดหนี้ต่ำกว่า 500 ได้ไหม       แก้ (BA, ศุกร์)
```

ผลของแต่ละข้อมี 4 แบบ: **แก้** · **ไม่ใช่ปัญหา** (พร้อมเหตุผล) · **ต้องถามต่อ** · **เลื่อน** ทุกข้อที่ต้องแก้มีชื่อคนรับผิดชอบ

## 📖 8. ประมาณเวลาทดสอบ

ประมาณการไม่ใช่คำสัญญา บอกทุกครั้งว่า **ตัวเลขมาจากไหน** และ **ตั้งอยู่บนข้อสมมติอะไร** งานเล็กประมาณได้แม่นกว่างานใหญ่ จึงแบ่งงานก่อนเสมอ (REF-097 §5.1.4)

| วิธี | ทำอย่างไร | ตัวอย่าง | ใช้เมื่อ |
|---|---|---|---|
| **อัตราส่วน** (Ratio) | ใช้สัดส่วนจากโครงการก่อน | ครั้งก่อน dev 300 ชม. ทดสอบ 120 ชม. (5:2) ครั้งนี้ dev 200 ชม. → ทดสอบ **80 ชม.** | มีข้อมูลขององค์กรเอง |
| **จากรอบที่ผ่านมา** (Extrapolation) | เฉลี่ยจากรอบล่าสุด | 3 sprint ล่าสุด 18, 22, 20 ชม. → sprint หน้า **20 ชม.** | ทำงานเป็นรอบ |
| **Wideband Delphi** และ **Planning Poker** | ต่างคนต่างประเมิน แล้วคุยกันเฉพาะที่ต่างกันมาก ทำซ้ำจนใกล้กัน | dev ให้ 3 tester ให้ 13 → tester รู้ว่าต้องเตรียมข้อมูล 4 แบบ | ไม่มีข้อมูลเก่า และมีหลายคนที่รู้งาน |
| **Three-point** | ประเมิน 3 ค่า แล้วถ่วงน้ำหนัก | ดูข้างล่าง | งานที่ไม่แน่นอน และต้องบอกช่วง |

### คำนวณ three-point

a = เร็วสุด · m = น่าจะเป็นที่สุด · b = ช้าสุด → **E = (a + 4m + b) ÷ 6** และ **SD = (b − a) ÷ 6**

| งาน (ชั่วโมง) | a | m | b | E | SD |
|---|---|---|---|---|---|
| ออกแบบ test | 3 | 5 | 9 | 5.33 | 1.00 |
| API test | 4 | 6 | 14 | 7.00 | 1.67 |
| UI test | 4 | 8 | 18 | 9.00 | 2.33 |
| Exploratory | 2 | 3 | 4 | 3.00 | 0.33 |
| **รวม** | | | | **24.33** | **3.06** |

- SD รวมไม่ใช่ผลบวก แต่เป็น √(1.00² + 1.67² + 2.33² + 0.33²) ใช้ได้เมื่องานไม่ขึ้นต่อกัน (สูตรสถิติทั่วไป ไม่ได้มาจาก syllabus)
- **พูดว่า:** "ประมาณ 24 ชั่วโมง ช่วง 21–27 ชั่วโมง ถ้า environment พร้อมวันจันทร์ ส่วนที่ไม่แน่นอนที่สุดคือ UI test" ดีกว่า "24.33 ชั่วโมง"
- **ที่มักลืม:** เตรียมข้อมูล · รอ environment · ทดสอบซ้ำหลังแก้บั๊ก · เขียนรายงาน

### Tester ทำอะไรตอนวางแผน (REF-097 §5.1.2)

| Release planning (มองทั้ง release) | Iteration planning หรือ sprint planning (มองรอบเดียว) |
|---|---|
| ช่วยเขียน user story และ acceptance criteria ให้ทดสอบได้ | ดูว่าแต่ละ story ทดสอบได้จริงไหม |
| ร่วมวิเคราะห์ความเสี่ยงของโครงการและผลิตภัณฑ์ | วิเคราะห์ความเสี่ยงของแต่ละ story |
| ประมาณงานทดสอบคร่าวๆ และเลือกแนวทาง | แตกงานทดสอบเป็น task แล้วประมาณทีละ task |

## 📖 9. จัดลำดับ test case

เวลาไม่เคยพอ จึงต้องรู้ว่าตัวไหนรันก่อน มี 3 วิธีที่ใช้บ่อย (REF-097 §5.1.5)

| วิธี | รันตัวไหนก่อน |
|---|---|
| **Risk-based** | ตัวที่คุมความเสี่ยงสูงสุด |
| **Coverage-based** | ตัวที่ครอบคลุมโค้ดมากที่สุด · แบบ *additional* เลือกตัวที่เพิ่มส่วน**ใหม่**มากที่สุดทีละตัว |
| **Requirements-based** | ตัวที่ผูกกับ requirement สำคัญที่สุด ตามที่ผู้เกี่ยวข้องจัดไว้ |

**ตัวอย่างความต่างของ coverage สองแบบ** (ตัวเลขคือส่วนของโค้ดที่ test รันผ่าน)

| Test | รันผ่าน | ลำดับแบบ coverage รวม | ลำดับแบบ additional |
|---|---|---|---|
| T1 | 1, 2, 3, 4, 5 | 1 | 1 |
| T2 | 1, 2, 3, 4 | 2 | **4** (ไม่มีส่วนใหม่) |
| T3 | 6, 7 | 3 | **2** (ใหม่ 2 ส่วน) |
| T4 | 8 | 4 | **3** (ใหม่ 1 ส่วน) |

แบบ additional ครบทั้ง 8 ส่วนหลังรันแค่ 3 ตัว

**สองเรื่องที่ทำให้ลำดับเปลี่ยน**
1. **Dependency** — ถ้าตัวสำคัญต้องพึ่งตัวที่สำคัญน้อยกว่า ต้องรันตัวหลังก่อน (ใน automation ควรตัด dependency ทิ้งด้วยการเตรียมข้อมูลผ่าน API — M16)
2. **ทรัพยากร** — เช่น ระบบของคู่ค้าเปิดให้ทดสอบเฉพาะช่วงบ่าย

**ดูแลชุด regression ให้ไม่บวม** (แนวปฏิบัติของหลักสูตร): แบ่งเป็น smoke, regression หลัก และชุดกลางคืน · ย้าย test ลงชั้นที่เร็วกว่าเมื่อทำได้ · รวมหรือลบตัวที่ตรวจเรื่องเดียวกัน · ทุกตัวต้องตอบได้ว่าผูกกับ requirement หรือความเสี่ยงข้อใด

---

## 🧪 Lab 03.1 — Test Plan 1 หน้า (45 นาที)
เขียน Test Plan สำหรับ "ShopLab release 1.1: เพิ่มคูปอง + checkout ใหม่" ด้วย template — ต้องมีความเสี่ยง ≥ 5 ข้อพร้อม mitigation

## 🧪 Lab 03.2 — RTM (45 นาที)
ทำ RTM ของ REQ-AUTH, REQ-CART, REQ-PRC ผูกกับ test case จาก Lab 02 และ test ที่มีอยู่ใน `tests/playwright` — ระบุ requirement ที่ยังไม่มี test

## 🧪 Lab 03.3 — Bug Bash + Bug Reports (60 นาที, Bug Mode ON)
หาบั๊ก ≥ 5 ตัว เขียน bug report ตาม template แนบหลักฐาน (screenshot + API response จาก DevTools)
**เกณฑ์ผ่าน:** เพื่อนร่วมชั้นทำซ้ำบั๊กได้จาก report โดยไม่ต้องถาม · severity/priority สมเหตุสมผล

## 🧪 Lab 03.4 — Test Summary Report (30 นาที)
รัน `npx playwright test` ทั้งใน Bug Mode ปิด/เปิด แล้วเขียน summary report ว่า "พร้อมปล่อยหรือไม่ เพราะอะไร"

## 🧪 Lab 03.5 — Review requirement ทั้งฉบับ (60 นาที, กลุ่ม 3–4 คนหรือทำคนเดียว)
ร่างข้างล่างคือ requirement ของฟีเจอร์ใหม่ใน ShopLab **มีจุดผิดฝังไว้** ให้ review ก่อนที่ dev จะเริ่มเขียน

| รหัส | ร่าง requirement: รายการโปรด (Wishlist) v0.1 |
|---|---|
| WSH-01 | ลูกค้าที่ login แล้วบันทึกสินค้าเข้ารายการโปรดได้ |
| WSH-02 | ผู้ใช้ทุกคนใช้รายการโปรดได้โดยไม่ต้อง login และเห็นรายการเดิมเมื่อเปลี่ยนเครื่อง |
| WSH-03 | เก็บได้สูงสุด 50 รายการต่อคน |
| WSH-04 | หน้ารายการโปรดต้องโหลดเร็ว |
| WSH-05 | เมื่อราคาสินค้าลดลง ระบบแจ้งลูกค้าทางอีเมลทันที |
| WSH-06 | กด "ย้ายทั้งหมดไปตะกร้า" แล้วสินค้าทุกชิ้นเข้าตะกร้าชิ้นละ 1 |
| WSH-07 | สินค้าที่ย้ายจากรายการโปรดเพิ่มจำนวนในตะกร้าได้ถึง 20 ชิ้น |
| WSH-08 | ระบบรองรับรายการโปรดไม่เกิน 100 รายการต่อบัญชี |
| WSH-09 | ลูกค้าลบสินค้าออกจากรายการโปรดได้ |
| WSH-10 | Admin ดูรายการโปรดของลูกค้าทุกคนได้ |

1. **วางแผน (5 นาที):** แบ่งบทบาทตาม M01 §7 และเขียนเกณฑ์จบ 1 ข้อ · ทำคนเดียวให้เป็นทั้ง reviewer และ scribe
2. **อ่านคนเดียว (20 นาที):** ใช้ [review-checklist.md](../templates/review-checklist.md) เทียบกับ [REQUIREMENTS.md](../../practice-app/REQUIREMENTS.md) ด้วย
3. **คุยกัน (20 นาที):** ตัดสินทีละข้อว่าแก้ ไม่ใช่ปัญหา ต้องถามต่อ หรือเลื่อน · ทำคนเดียวให้เว้น 10 นาทีแล้วกลับมาตัดสินเอง
4. **เขียนใหม่ (15 นาที):** เลือก 2 ข้อที่แย่ที่สุดมาเขียนใหม่ให้ทดสอบได้

**เกณฑ์ผ่าน:** พบ ≥ 7 จุด มีครบทั้ง 4 ประเภท (ไม่ชัด, ไม่ครบ, ขัดกัน, ทดสอบไม่ได้) · อย่างน้อย 1 จุดขัดกับ REQUIREMENTS.md ที่มีอยู่ · 2 ข้อที่เขียนใหม่มีตัวเลขหรือผลลัพธ์ที่วัดได้
> 💡 ไม่มีจุดไหนในนี้หาเจอด้วยการรันโปรแกรม เพราะยังไม่มีโปรแกรม นี่คือคุณค่าของ static testing

## 🧪 Lab 03.6 — ประมาณเวลาและจัดลำดับ (60 นาที)
**ส่วนที่ 1 — ประมาณเวลา** ของ "release 1.1: คูปอง + checkout ใหม่"

| งาน (ชั่วโมง) | a | m | b |
|---|---|---|---|
| Review requirement | 2 | 3 | 4 |
| ออกแบบ test | 4 | 6 | 8 |
| API test | 6 | 9 | 18 |
| UI test | 5 | 8 | 17 |
| เตรียมข้อมูลและ environment | 1 | 2 | 9 |

ข้อมูลเพิ่ม: release ก่อน dev 80 ชม. ทดสอบ 32 ชม. · release นี้ dev 70 ชม. · 3 sprint ล่าสุดใช้เวลาทดสอบ 26, 34, 30 ชม. · มี tester 1 คน ทำได้จริง 30 ชม. ก่อนวันปล่อย

1. คำนวณด้วย three-point (E และ SD ของแต่ละงานและผลรวม), อัตราส่วน และค่าเฉลี่ยจากรอบที่ผ่านมา
2. บอกงานที่ไม่แน่นอนที่สุด และวิธีลดความไม่แน่นอนนั้น
3. เขียนตอบหัวหน้าไม่เกิน 5 บรรทัด: ทันหรือไม่ ช่วงเวลาเท่าไร ข้อสมมติคืออะไร และถ้าไม่ทันเสนอทางเลือกอะไร

**ส่วนที่ 2 — จัดลำดับ** (คะแนนเท่ากันให้เรียงตามตัวอักษร)

| TC | ทดสอบ | Risk | Priority ของ requirement | ส่วนของโค้ดที่รันผ่าน | ต้องรันหลัง | นาที |
|---|---|---|---|---|---|---|
| A | สลับภาษา TH/EN | 1 | 4 | 1, 12 | – | 5 |
| B | คูปองและ VAT | 9 | 1 | 4, 5, 6, 7, 8 | E | 15 |
| C | ยกเลิก order คืน stock | 6 | 3 | 9, 10, 11 | E | 10 |
| D | Login | 4 | 1 | 1, 2 | – | 3 |
| E | เพิ่มสินค้าลงตะกร้า | 6 | 2 | 2, 3, 4 | D | 5 |
| F | เกณฑ์ส่งฟรี | 6 | 2 | 5, 6, 7, 8 | E | 10 |

4. เรียงลำดับ 4 แบบ: risk, requirement, coverage รวม และ additional coverage (ยังไม่ต้องสนใจ dependency)
5. เรียงแบบ risk ใหม่ให้รันได้จริงตามช่อง "ต้องรันหลัง"
6. มีเวลาแค่ 30 นาที จะรันตัวไหน และรายงานความเสี่ยงที่เหลืออย่างไร
7. F ไม่เพิ่ม coverage เลย ควรลบทิ้งไหม เพราะอะไร

**เกณฑ์ผ่าน:** ตัวเลขทั้ง 3 วิธีถูกและแสดงที่มา · คำตอบถึงหัวหน้าบอกเป็นช่วงพร้อมข้อสมมติ · ลำดับในข้อ 5 ไม่ผิด dependency · ข้อ 6 บอกสิ่งที่**ไม่ได้**ทดสอบ

---

## ✅ Check Your Understanding
1. บั๊ก "ปุ่ม Checkout หายบน iPhone SE" — severity/priority ควรเป็นอย่างไร? ตอบพร้อมเหตุผล
2. RTM ช่วยอะไรเมื่อ requirement REQ-PRC-03 เปลี่ยนเป็น "ส่งฟรีเมื่อ ≥ 1,500"?
3. Exit criteria ต่างจาก Entry criteria อย่างไร? ยกตัวอย่างอย่างละ 1
4. Dev ปิดบั๊กเป็น "Cannot reproduce" — tester ควรทำอย่างไร?
5. Defect leakage สูงขึ้นจาก 5% เป็น 20% บอกอะไร?
6. งานหนึ่งประเมินได้ a = 6, m = 9, b = 18 ชั่วโมง E และ SD เป็นเท่าไร และควรบอกหัวหน้าว่าอย่างไร?
7. Requirement เขียนว่า "ระบบต้องค้นหาสินค้าได้รวดเร็ว" ผิดข้อใดใน 5 คำถาม และจะเขียนใหม่อย่างไร?
8. Test ที่สำคัญที่สุดต้องใช้ order ที่ test สำคัญน้อยกว่าเป็นคนสร้าง ควรรันตัวไหนก่อน และระยะยาวควรแก้อย่างไร?

<details><summary>เฉลย</summary>

1. Severity: Critical/Major (ผู้ใช้กลุ่มหนึ่งซื้อไม่ได้เลย) · Priority: ขึ้นกับสัดส่วนผู้ใช้ iPhone SE — มักเป็น High
2. หา test case/automation ที่ผูกกับ REQ-PRC-03 ได้ทันที เพื่อแก้ค่าคาดหวังและ boundary (1,499/1,500/1,501)
3. Entry = เงื่อนไขก่อนเริ่มทดสอบ (เช่น build deploy บน test env แล้ว, smoke ผ่าน) · Exit = เงื่อนไขหยุด/พร้อมปล่อย (เช่น ไม่มีบั๊ก Critical ค้าง)
4. ตรวจ environment/data/ขั้นตอนที่ต่างกัน, เพิ่มหลักฐาน (video, trace, HAR, log, timestamp), นัด pair กับ dev ทำซ้ำด้วยกัน
5. การทดสอบก่อนปล่อยหลุดบั๊กมากขึ้น — ต้องทบทวน coverage, test data, environment parity, หรือเวลาทดสอบที่ถูกบีบ
6. E = (6 + 36 + 18) ÷ 6 = **10** และ SD = (18 − 6) ÷ 6 = **2** → "ประมาณ 10 ชั่วโมง ช่วง 8–12 ชั่วโมง" พร้อมข้อสมมติ
7. ไม่ชัดและทดสอบไม่ได้ เพราะ "รวดเร็ว" ไม่มีตัวเลข เช่น "ผลค้นหาแสดงภายใน 500 ms ที่ p95 เมื่อมีผู้ใช้พร้อมกัน 20 คน" (ตัวเลขต้องให้เจ้าของ requirement ยืนยัน)
8. รันตัวที่สร้าง order ก่อน เพราะเป็น dependency · ระยะยาวให้ test สำคัญสร้าง order เองผ่าน API จะได้ไม่ต้องพึ่งกัน
</details>

## 📋 Skills Checklist
- [ ] เขียน Test Plan 1 หน้าที่มี risk + entry/exit criteria
- [ ] ทำ RTM และหา coverage gap ได้
- [ ] เขียน bug report ที่คนอื่นทำซ้ำได้ทันที
- [ ] อธิบาย severity vs priority พร้อมตัวอย่าง
- [ ] Review เอกสารด้วย checklist แล้วเขียนสิ่งที่พบเป็นคำถามที่ตอบได้
- [ ] ประมาณเวลาด้วยอย่างน้อย 2 วิธี และบอกเป็นช่วงพร้อมข้อสมมติ
- [ ] จัดลำดับ test case และบอกความเสี่ยงของสิ่งที่ไม่ได้รัน

## 🚀 Real-world Notes
- เครื่องมือที่พบบ่อย: **Jira + Xray/Zephyr**, **Azure DevOps Test Plans**, **TestRail**, **Qase** — หลักการเหมือนกัน
- แนบ **Playwright trace** (`trace.zip`) หรือ **Robot log.html** กับบั๊ก ช่วยให้ dev แก้เร็วขึ้นมาก
- ประชุม **bug triage** สั้นๆ ทุกวัน/สัปดาห์ ร่วมกับ PO และ dev lead
- เก็บเวลาที่ใช้จริงเทียบกับที่ประมาณไว้ทุก sprint ผ่านไปไม่กี่รอบจะมีข้อมูลของทีมเองให้ใช้กับวิธีอัตราส่วนและค่าเฉลี่ย
- ถ้าถูกขอให้ลดเวลา อย่าลดตัวเลข ให้ลด **ขอบเขต** แล้วบอกว่าความเสี่ยงใดจะไม่ถูกทดสอบ

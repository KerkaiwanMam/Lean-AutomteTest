# M20 — Quality Strategy, Metrics & Leadership

> **Level 5 · Expert** · ⏱ 6 ชม. · Prerequisite: Level 4

## 🎯 Learning Objectives
1. เขียน **Test Strategy** ระดับผลิตภัณฑ์/องค์กร แบบ **risk-based**
2. เลือก **metrics** ที่ขับเคลื่อนพฤติกรรมที่ดี และหลีกเลี่ยง vanity metrics
3. ทำ **code review** ของ test code ด้วย checklist
4. ประเมินระดับ **test maturity** ของทีมและวาง roadmap ปรับปรุง
5. **สื่อสาร** คุณภาพกับผู้บริหาร, mentor ทีม, จัดการ stakeholder
6. แยก **project risk** กับ **product risk** และเลือกวิธีรับมือแต่ละข้อได้

---

## 📖 1. Risk-based Testing
**Risk = Likelihood × Impact** · ทดสอบหนัก/ลึก/อัตโนมัติก่อน ในพื้นที่เสี่ยงสูง

| พื้นที่ ShopLab | Likelihood | Impact | Risk | แนวทาง |
|---|---|---|---|---|
| Pricing/coupon/VAT | สูง (กฎซับซ้อน) | สูง (เงิน, กฎหมายภาษี) | 🔴 | unit + API decision table + UI 1 flow |
| Checkout/payment | กลาง | สูงมาก | 🔴 | E2E smoke ทุก PR + contract กับ payment |
| Access control | กลาง | สูงมาก (data breach) | 🔴 | API security suite ทุก PR |
| Catalog search/sort | กลาง | กลาง | 🟠 | API + UI regression |
| Admin import CSV | กลาง | กลาง | 🟠 | API + data checks |
| Language toggle | ต่ำ | ต่ำ | 🟢 | manual exploratory ต่อ release |

จัด **risk workshop** กับ PO/dev/ops ทุก release ใหญ่ — ใช้ product risk register

### Project risk กับ product risk (REF-097 §5.2.2)

ตารางข้างบนมีแต่ product risk ทั้งที่หลาย release พังเพราะ project risk

| | Product risk | Project risk |
|---|---|---|
| ถามว่า | **ของที่ส่ง** จะผิดตรงไหน | **งาน** จะไม่เสร็จเพราะอะไร |
| ตัวอย่าง | คำนวณ VAT ผิด · ช้า · ข้อมูลรั่ว | ประมาณเวลาผิด · tester ลาออก · scope งอก · ผู้ขายส่ง API ช้า |
| กระทบ | ผู้ใช้ รายได้ ชื่อเสียง กฎหมาย | กำหนดส่ง งบ ขอบเขต |
| ใครรับมือ | ทีมทดสอบ dev และ PO | Project manager หรือ lead ร่วมกับทีม |
| ใช้การทดสอบลดได้ไหม | ได้ | ส่วนใหญ่ไม่ได้ ต้องจัดการด้วยแผน |

แถว "ใครรับมือ" และ "ใช้การทดสอบลดได้ไหม" เป็นแนวทางของหลักสูตร

### เจอความเสี่ยงแล้วทำอะไรได้บ้าง (REF-097 §5.2.4)

| ทางเลือก | แปลว่า | ตัวอย่าง |
|---|---|---|
| **Mitigate** (ลด) | ทำให้โอกาสหรือผลกระทบน้อยลง | decision table ของราคาที่ชั้น unit และ API · review requirement · ให้คนนอกทีมทดสอบ |
| **Accept** (ยอมรับ) | รู้แล้วและไม่ทำอะไร โดยมีคนที่มีอำนาจรับไว้ | ปุ่มสลับภาษาเพี้ยนบนเบราว์เซอร์เก่า |
| **Transfer** (โอน) | ให้คนอื่นรับผลแทน | ให้ผู้ให้บริการจ่ายเงินเป็นคนเก็บเลขบัตร |
| **Contingency** (แผนสำรอง) | เตรียมไว้ใช้เมื่อเกิดจริง | feature flag ปิดคูปองได้ทันที |

ความเสี่ยงไม่จบที่ตาราง ต้อง **ติดตาม**: วิธีที่ใช้ได้ผลไหม มีความเสี่ยงใหม่ไหม ให้ดูใหม่ทุก sprint · "ยอมรับ" ต้องมีชื่อคนรับและวันที่ ไม่ใช่แค่ไม่มีใครพูดถึง

## 📖 2. Test Strategy document
หัวข้อ (ดู [test-strategy-template.md](../templates/test-strategy-template.md)): ขอบเขตและเป้าหมายคุณภาพ · risk profile · test levels & types ต่อชั้น · automation strategy (pyramid, tools, ownership) · environments & data · CI/CD & quality gates · NFR (performance, security, a11y) · defect management · metrics & reporting · roles & skills · continuous improvement

## 📖 3. Metrics ที่ดี vs แย่
| ✅ ใช้ได้ (outcome/flow) | ❌ ระวัง (vanity/เล่นเกมได้) |
|---|---|
| Defect leakage / escaped defects (ตาม severity) | จำนวน test case |
| Feedback time ของ pipeline (PR → ผล) | จำนวนบั๊กที่ tester แต่ละคนพบ |
| Flaky rate และ MTTR ของ test ที่พัง | % automation (ถ้าไม่ดูคุณภาพ test) |
| Change failure rate, lead time (DORA) | code coverage เป็นเป้าหมายตายตัว |
| Requirement/risk coverage | pass rate 100% (อาจแปลว่า test ไม่จับอะไร) |
| **Mutation score / bug-mode detection rate** | |

> 🔑 **Bug Mode detection rate** ของ ShopLab คือ "mutation testing แบบง่าย": ฝังบั๊ก 13 ตัว → suite จับได้กี่ตัว? reference framework จับได้ **13/13** — นี่คือหลักฐานคุณค่าของ test ที่ดีกว่า "จำนวน test"
> ระดับมืออาชีพ: mutation testing จริงด้วย **Stryker** (JS/TS), **mutmut** (Python), **PIT** (Java)

**นิยามให้ตรงกันก่อนรายงาน** (นิยามของหลักสูตร)
| Metric | นับอย่างไร | ได้จาก |
|---|---|---|
| First-run pass rate | ผ่านตั้งแต่รอบแรก ÷ ที่รันทั้งหมด | รายงานของ runner ที่เปิด retry |
| Flaky rate | ล้มรอบแรกแต่ผ่านเมื่อ retry ÷ ที่รันทั้งหมด | รายงานเดียวกัน |
| Maintenance effort | เวลาที่ใช้แก้ test โดยไม่ใช่เพราะบั๊กของระบบ | บันทึกงานของทีม |

รายงานสองตัวแรกคู่กันเสมอ suite ที่ "ผ่าน 100%" หลัง retry อาจผ่านรอบแรกแค่ส่วนเดียว

## 📖 4. Code review ของ test code
Checklist (ใช้ใน PR):
- [ ] ชื่อ test บอกพฤติกรรม + ผลที่คาดหวัง
- [ ] มี assertion ที่ตรวจผลทางธุรกิจ (ไม่ใช่แค่ "ไม่ error")
- [ ] ไม่มี hard-coded wait / magic numbers / credentials
- [ ] locator ทนทาน (role/label/testid) อยู่ใน page object
- [ ] test อิสระ ข้อมูลของตัวเอง cleanup ถูก
- [ ] ทดสอบที่ชั้นที่เหมาะสม (ไม่ใช่ UI ทุกอย่าง)
- [ ] รันผ่านด้วย `--repeat-each` (สำหรับ test ใหม่)
- [ ] ถ้าเป็น regression ของบั๊ก: อ้าง bug ID และเคย fail กับโค้ดที่มีบั๊ก

## 📖 5. Test maturity
| ระดับ | Process area ใน TMMi v2.0 (REF-082) | ตัวอย่างของหลักสูตร |
|---|---|---|
| 1 Initial | ไม่มี ทุกองค์กรอยู่ระดับนี้เป็นอย่างน้อย | manual ล้วน, ทดสอบท้าย project |
| 2 Managed | test policy และ strategy, planning, monitoring และ control, design และ execution, environment, implementation และ habit | มี test plan/case, bug tracking, automation บางส่วนรันมือ |
| 3 Defined | test organization, training, process และ integration, **non-functional testing**, peer review | automation ใน CI, pyramid, test data strategy, NFR test |
| 4 Measured | test measurement, product quality evaluation | metrics, quality gates, flaky management |
| 5 Optimization | defect prevention, quality control, test process optimization | whole-team quality, shift-left/right, data-driven improvement |
**TMMi** เป็นโมเดล 5 ระดับแบบ staged จะถึงระดับใดต้องผ่านทุก process area ของระดับนั้นและระดับที่ต่ำกว่า เอกสารระบุว่าการข้ามระดับมักได้ผลตรงข้าม แต่หยิบ process area ของระดับสูงกว่ามาใช้ก่อนได้ถ้าตรงกับความต้องการ (REF-082) คอลัมน์ขวาเป็นตัวอย่างของหลักสูตร ไม่ใช่นิยามทางการ · อีกโมเดลคือ **TPI NEXT** (Sogeti) แบบ continuous ที่ประเมินและปรับปรุงทีละ key area ได้

## 📖 6. Leadership & communication
- **รายงานผู้บริหาร:** 1 หน้า — สถานะ (🟢🟠🔴), ความเสี่ยงหลัก 3 ข้อ, สิ่งที่ต้องการให้ตัดสินใจ — ไม่ใช่ตาราง pass/fail 500 แถว
- **พูดภาษาธุรกิจ:** "บั๊ก VAT ทำให้ใบกำกับภาษีผิด เสี่ยงค่าปรับสรรพากร" ดีกว่า "BUG-02 severity major"
- **Mentoring:** pair testing, code review ที่สอน (ถาม "ทำไม" แทนสั่ง), lunch & learn
- **Influencing dev:** testability, `data-testid`, unit test, test hooks — แสดงข้อมูลว่าประหยัดเวลาได้เท่าไร
- **ประมาณการงานทดสอบ:** ใช้อย่างน้อย 2 วิธีจาก M03 §8 แล้วรายงานเป็นช่วงพร้อมข้อสมมติ เผื่อ environment, data และรอบแก้บั๊ก

---

## 🧪 Lab 20.1 — Test Strategy (90 นาที)
เขียน Test Strategy ของ ShopLab (≤ 5 หน้า) ด้วย template — ต้องมี risk matrix, pyramid ที่มีตัวเลข, quality gates, metrics 5 ตัวพร้อมเป้าหมาย

## 🧪 Lab 20.2 — Detection rate (45 นาที)
รัน suite ของตัวเอง (จาก Lab 15.2) ใน Bug Mode — คำนวณ detection rate ต่อ BUG-ID · บั๊กที่จับไม่ได้ เพิ่ม test ให้จับได้ · สรุปเป็น 1 slide

## 🧪 Lab 20.3 — Review a PR (30 นาที)
review PR ของเพื่อน (จาก Lab 18.1) ด้วย checklist หัวข้อ 4 ให้ comment ≥ 5 ข้อแบบสร้างสรรค์

## 🧪 Lab 20.4 — Executive update (30 นาที)
สมมติพรุ่งนี้ release: Bug Mode ON = production candidate → เขียน email 150 คำถึง CTO ว่าควรปล่อยหรือไม่

## 🧪 Lab 20.5 — Risk register สองชนิด (30 นาที)
สถานการณ์: ShopLab จะเพิ่มการจ่ายเงินด้วย QR ใน 4 สัปดาห์ · API เป็นของบริษัทภายนอกและยังไม่เสร็จ · tester คนเดียวที่รู้เรื่อง payment ลาพักสัปดาห์ที่ 3 · กฎ VAT เหมือนเดิม
1. เขียนความเสี่ยง ≥ 8 ข้อ เป็น product risk ≥ 4 และ project risk ≥ 3
2. ให้คะแนน likelihood และ impact 1–3 แล้วคูณกัน
3. เลือกทางรับมือของแต่ละข้อ พร้อมชื่อบทบาทที่รับผิดชอบและสัญญาณเตือนว่ากำลังจะเกิด

**เกณฑ์ผ่าน:** แยกสองชนิดถูกทุกข้อ · ใช้ทางรับมือ ≥ 3 แบบ · 3 ข้อที่คะแนนสูงสุดมีวันตรวจครั้งถัดไป

---

## ✅ Check Your Understanding
1. ทำไม "จำนวน test case" เป็น metric ที่อันตราย?
2. Risk สูงแต่ automation ยาก ควรทำอย่างไร?
3. Mutation testing วัดอะไร?
4. รายงานผู้บริหารควรมีอะไรบ้าง?
5. "ทีมภายนอกส่ง API ช้า 2 สัปดาห์" กับ "API คืนยอดเงินผิดเมื่อมีทศนิยม" ข้อใดเป็น project risk ข้อใดเป็น product risk?
6. ทีมรู้ว่าหน้ารายงานช้าแต่ไม่แก้ใน release นี้ จะเรียกว่า "ยอมรับความเสี่ยง" ได้เมื่อมีอะไร?

<details><summary>เฉลย</summary>

1. กระตุ้นให้สร้าง test ซ้ำซ้อน/คุณค่าต่ำ ไม่สะท้อนความสามารถในการจับบั๊ก
2. ทดสอบเชิงลึกแบบ manual/exploratory + ผลักดัน testability (hook, API) + automate ที่ชั้นล่างแทน
3. ความสามารถของ test suite ในการ "จับ" การเปลี่ยนแปลงโค้ดที่ผิด (คุณภาพของ test ไม่ใช่ของโค้ด)
4. สถานะรวม, ความเสี่ยงสำคัญ + ผลกระทบทางธุรกิจ, ข้อเสนอ/สิ่งที่ต้องการตัดสินใจ, แนวโน้ม
5. ส่งช้า = **project risk** (กระทบกำหนดส่ง) · ยอดเงินผิด = **product risk** (กระทบคุณภาพของสิ่งที่ส่ง)
6. เมื่อคนที่มีอำนาจตัดสินใจรับไว้อย่างชัดเจน มีบันทึกชื่อ วันที่ เหตุผล และวันที่จะกลับมาดูใหม่
</details>

## 📋 Skills Checklist
- [ ] เขียน risk-based test strategy ได้
- [ ] แยก project risk กับ product risk และเลือกทางรับมือได้
- [ ] เลือกและนำเสนอ metrics ที่มีความหมาย
- [ ] review test code อย่างเป็นระบบ
- [ ] สื่อสารสถานะคุณภาพกับผู้บริหารได้

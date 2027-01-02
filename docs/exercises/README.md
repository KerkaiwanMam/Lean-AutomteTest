# ✍️ แบบฝึกหัดและ Assignment — ดูตรงนี้ก่อนว่าอะไรอยู่ที่ไหน

> โฟลเดอร์นี้คือ **จุดเริ่มของงานที่ต้องลงมือทำ** ส่วนเนื้อหาที่ไว้อ่านอยู่ที่ [docs/modules/](../modules/) และเฉลยของผู้สอนอยู่ที่ [docs/instructor/](../instructor/)

## หลักจำ: อ่าน → ทำ → ตรวจ

| ขั้น | ใช้ทำอะไร | อยู่ที่ไหน | ผู้เรียนเปิดได้เมื่อไร |
|---|---|---|---|
| 📖 **อ่าน** | ทฤษฎี ตัวอย่าง quiz | `docs/modules/`, `docs/cheatsheets/`, `docs/templates/` | ทุกเมื่อ |
| ✍️ **ทำ** | แบบฝึก, assignment, ไฟล์เริ่มต้น (starter) | `docs/exercises/` · lab ท้ายแต่ละโมดูล · `docs/assessments/` · `tests/*/exercises/` | ทุกเมื่อ |
| 🔑 **ตรวจ** | เฉลย, ตัวเลขที่วัดได้, รายการบั๊ก | `docs/instructor/` · `tests/robot/solutions/` · ไฟล์ `*.solution.*` ของ Playwright | **หลังลองทำเอง** (repo เป็น public จึงเปิดได้ แต่เป็น spoiler) |

## Robot Framework

| ส่วน | อยู่ที่ | สถานะ |
|---|---|---|
| เริ่มจากศูนย์ทีละขั้น | [Robot Framework ทีละขั้น](../robot-step-by-step/README.md) — 9 บท พร้อมเฉลยที่รันได้ `tests/robot-step-by-step/stepNN/` | ✅ |
| คำอธิบายและโจทย์ | [robot/workbook.md](robot/workbook.md) — 9 ระดับ 49 แบบฝึก ตามบทของ handbook (ระดับ 8 อิง M05, M12, M16, M17) | ✅ |
| งานที่ให้คะแนน | [robot/assignments.md](robot/assignments.md) — A1–A5 + Capstone | ✅ |
| ไฟล์เริ่มต้น (starter) | [`tests/robot/exercises/`](../../tests/robot/exercises/README.md) | ✅ 5 ไฟล์ + โฟลเดอร์ระดับ 8 (`L8_parallel/`, `L8_automate/`) |
| เฉลยที่รันได้ ⚠️ spoiler | [`tests/robot/solutions/`](../../tests/robot/solutions/README.md) | ✅ |
| เฉลยพร้อมตัวเลขที่วัด ⚠️ spoiler | [docs/instructor/robot-workbook-keys.md](../instructor/robot-workbook-keys.md) | ✅ |
| Lab ท้ายโมดูล | Lab 11.1–11.4 ใน [M11](../modules/M11-robot-framework-fundamentals.md) · Lab 12.1–12.4 ใน [M12](../modules/M12-robot-framework-advanced.md) · Lab 13.3 ใน [M13](../modules/M13-api-testing.md) · Lab 14.2 ใน [M14](../modules/M14-database-data-testing.md) | ✅ เฉลยมีเฉพาะ Lab 12.2 |

## Playwright

| ส่วน | อยู่ที่ | สถานะ |
|---|---|---|
| คำอธิบายและโจทย์ | ยังไม่มี workbook แยกเล่มเหมือนฝั่ง Robot — แบบฝึกอยู่ท้ายโมดูล: Lab 09.1–09.4 ใน [M09](../modules/M09-playwright-fundamentals.md) · Lab 10.1–10.4 ใน [M10](../modules/M10-playwright-advanced.md) · Lab 13.2 ใน [M13](../modules/M13-api-testing.md) · Lab 15.4 ใน [M15](../modules/M15-framework-architecture.md) · Lab 17.1–17.3 ใน [M17](../modules/M17-flaky-tests-debugging.md) | 🟡 ดู [playwright/README.md](playwright/README.md) |
| งานที่ให้คะแนน | [SA2](../assessments/SA2-locators-first-script.md) (locator + script แรก) · [SA3](../assessments/SA3-automate-checkout.md) (ทำร่วมกับ Robot) | ✅ |
| ไฟล์เริ่มต้น (starter) | [`tests/playwright/tests/exercises/`](../../tests/playwright/tests/exercises/README.md) — เปิดด้วย `EXERCISES=1` | ✅ 3 ชุด |
| เฉลย ⚠️ spoiler | ไฟล์ `*.solution.spec.ts` ในโฟลเดอร์เดียวกับ starter · [docs/instructor/exercise-keys.md](../instructor/exercise-keys.md) (Lab 15.4, 17.2) · [docs/instructor/assessment-keys.md](../instructor/assessment-keys.md) (SA2, SA3) | ✅ |

## งานที่ไม่ผูกกับเครื่องมือเดียว

| งาน | อยู่ที่ | หมายเหตุ |
|---|---|---|
| Skills Assessment 1 (ออกแบบ test) · SA4 (review framework + pipeline + non-functional) | [docs/assessments/](../assessments/README.md) | SA4 รีวิว Robot suite สร้าง pipeline และตรวจ non-functional 2 ด้าน |
| Lab ที่ไม่ใช้เครื่องมือเฉพาะ (M01–M08, M16, M18–M21) | ท้ายแต่ละโมดูลใน [docs/modules/](../modules/) | – |
| Lab 01b.1–01b.5 (ประเภทการทดสอบ, batch, file, DB, สถาปัตยกรรม) | [M01b](../modules/M01b-test-types-in-practice.md) | reference test ของ Lab 01b.3 อยู่ที่ `tests/playwright/tests/ui/file-interface.admin.spec.ts` |
| Final Exam | [docs/instructor/final-exam/](../instructor/final-exam/README.md) | ผู้สอนเท่านั้น |

## ข้อตกลงเรื่องไฟล์โค้ดที่ "เป็นแบบฝึก"

- **ไฟล์เริ่มต้นตั้งใจให้ผิด** (flaky, refactor kata, ไวยากรณ์พัง) จึงไม่รวมในการรันปกติและ CI: Playwright ต้องเปิดด้วย `EXERCISES=1` · Robot เก็บไว้นอก `tests/robot/tests/`
- **โค้ดที่รันได้อยู่ใกล้ระบบที่ทดสอบ** (`tests/playwright/`, `tests/robot/`) เพราะ path ที่ใช้ร่วมกัน (resource, fixture, config) ต้องหากันเจอ ส่วน **เอกสารโจทย์อยู่ใน `docs/exercises/`** ทั้งหมด
- **Reference suite** ใน `tests/playwright/tests/{api,ui,...}` และ `tests/robot/tests/` เป็นตัวอย่างที่ผู้เรียนอ่านและเรียนรู้ ไม่ใช่แบบฝึก — ดู README ในแต่ละโฟลเดอร์

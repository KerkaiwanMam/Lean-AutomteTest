# ✍️ Robot Framework — แบบฝึกและ Assignment

| ไฟล์ | คืออะไร |
|---|---|
| [Robot Framework ทีละขั้น](../../robot-step-by-step/README.md) | 9 บทสำหรับคนเพิ่งเริ่ม: test แรก → ShopLab → แบ่งไฟล์ → แบ่งโฟลเดอร์ → ค่าตั้งตามสภาพแวดล้อม → Python library + data-driven · เฉลยรันได้ทุกบทที่ `tests/robot-step-by-step/stepNN/` — ทำก่อน workbook |
| [workbook.md](workbook.md) | 9 ระดับ 49 แบบฝึก จากติดตั้งจนถึงระดับโปร (ระดับ 3: รอแบบ Selenium เทียบ Browser, Page Object 3 แบบ, XPath แกะเอง และเพิ่มหน้าจอใหม่ด้วยใบรับ · ระดับ 5: กับดักไวยากรณ์และกับดักจากหน้างาน · ระดับ 6: ย้ายตรรกะเป็น Python พร้อม parity · ระดับ 8: รันขนาน วัด flaky ด่านกันพลาด ตัดสินว่าจะ automate อะไร และรายงานหน้าเดียวถึงคนตัดสินใจ) — ใช้คู่กับ [คู่มือช่าง Robot Framework](../../site/handbook/robot-framework-handbook.html) (22 บท), [Field Manual](../../site/handbook/robot-framework-field-manual.html) (11 หัวข้อ) และ M11–M12 |
| [assignments.md](assignments.md) | A1–A5 และ Capstone — โจทย์แบบงานจริง พร้อม rubric 100 คะแนนและคำสั่ง grader |

**โค้ดที่เกี่ยวข้อง** (อยู่นอกโฟลเดอร์นี้โดยตั้งใจ ดูเหตุผลใน [../README.md](../README.md)):
- ไฟล์เริ่มต้น → [`tests/robot/exercises/`](../../../tests/robot/exercises/README.md)
- เฉลยที่รันได้ ⚠️ spoiler → [`tests/robot/solutions/workbook/`](../../../tests/robot/solutions/workbook/README.md)
- เฉลยพร้อมตัวเลขที่วัด ⚠️ spoiler → [`docs/instructor/robot-workbook-keys.md`](../../instructor/robot-workbook-keys.md)

## 🗓️ เส้นทาง 90 วัน (สำหรับคนที่เพิ่งเข้าทีม automation)

ใช้ workbook เป็นแผน 3 ช่วง ช่วงละประมาณ 30 วันทำงาน แต่ละช่วงมี **เกณฑ์ผ่านที่วัดได้** ไม่ใช่ "อ่านครบแล้ว" — ผ่านเกณฑ์ก่อนค่อยขึ้นช่วงถัดไป

| ช่วง | เป้าหมาย | แบบฝึก | รู้ได้อย่างไรว่าผ่าน |
|---|---|---|---|
| **วันที่ 1–30** | อ่านผลออก แก้ของเดิมเป็น | ระดับ 0–2 · 3.1–3.3 · 3.7 · 5.3–5.5 | test พัง 3 ครั้งติด แล้วหาต้นเหตุจาก `log.html` ได้เองโดยไม่ต้องถาม · รัน `robot --dryrun` + `tools/check_keyword_calls.py` ก่อน commit ทุกครั้งจนเป็นนิสัย |
| **วันที่ 31–60** | เพิ่มของใหม่ได้ | 3.4–3.6 · **3.8** · ระดับ 4 · 6.1 · 6.6 | เพิ่มหน้าจอใหม่ได้ภายในครึ่งวันตามใบรับหน้าจอ แตะไม่เกิน 4 ที่ และผ่านตั้งแต่รอบที่ 2 · ตรรกะที่ unit test ได้ย้ายไป Python พร้อม test · ข้อความ fail ครบ 3 ส่วน (อะไรพัง · หลักฐาน · เช็กอะไรต่อ) |
| **วันที่ 61–90** | ตัดสินใจแทนทีมได้ | 5.1–5.2 · **5.6** · 6.2–6.5 · ระดับ 7 · ระดับ 8 | แยก flaky ได้ว่าเป็นเรื่องการรอ / locator / ข้อมูลค้าง พร้อมอัตราและช่วงความเชื่อมั่น (8.5) · review โค้ดคนอื่นตาม [framework-review-checklist](../../templates/framework-review-checklist.md) (7.4) · เขียนรายงาน "ปล่อยได้ไหม" หน้าเดียวจากไฟล์ผล (8.8) · มีคนใหม่เข้าทีมแล้วคุณเป็นคนสอนเขา |

เครื่องมือเปลี่ยนทุกไม่กี่ปี แต่ปัญหาเดิมเสมอ: ระบุ element ให้ถูกตัว · รู้ว่าหน้าพร้อมเมื่อไร · เก็บหลักฐานที่คนอื่นเชื่อ · เขียนให้คนถัดไปแก้ต่อได้ — ถ้าเข้าใจปัญหา การย้ายไป Playwright (M09–M10) ใช้เวลาไม่กี่สัปดาห์ ดูตารางแปลงแนวคิดใน [M12 Real-world Notes](../../modules/M12-robot-framework-advanced.md#-real-world-notes)

> เส้นทางนี้ดัดแปลงจากคู่มือหน้างานของผู้เขียนคอร์ส (ชื่อแบบฝึกผูกกับ workbook ฉบับนี้)

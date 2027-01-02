# Glossary — คำศัพท์เฉพาะของหลักสูตร

> คอลัมน์ **Canonical spelling** ใช้โดย `4. script folder/text_lint.py` ตรวจการสะกด — ใส่เฉพาะชื่อเฉพาะ (proper noun) ที่ต้องสะกดแบบเดียวทั้งหลักสูตร; คำทั่วไปเว้นว่าง

| Term | Canonical spelling | ภาษาไทย / คำอธิบาย | Module |
|---|---|---|---|
| Error / Defect / Failure | | ความผิดพลาดของคน / ข้อบกพร่องในงาน / อาการผิดที่สังเกตได้ | M01 |
| Testing / Debugging | | หาว่าระบบทำผิดหรือไม่ / หาสาเหตุและแก้ | M01 |
| Static testing | | ตรวจงานโดยไม่รันโปรแกรม ด้วยการ review หรือเครื่องมือวิเคราะห์ | M01 |
| Review (informal, walkthrough, technical review, inspection) | | การอ่านตรวจเอกสารหรือโค้ด 4 ชนิด เรียงจากเป็นทางการน้อยไปมาก | M01 |
| Maintenance testing | | ทดสอบระบบที่ใช้งานอยู่แล้วเมื่อมีการแก้ไข ย้าย หรือเลิกใช้ | M01 |
| Impact analysis | | หาว่าการเปลี่ยนแปลงกระทบส่วนใด เพื่อกำหนดขอบเขต regression | M01 |
| Equivalence Partitioning (EP) | | การแบ่งกลุ่มค่าที่ระบบน่าจะทำงานเหมือนกัน แล้วทดสอบตัวแทนกลุ่มละค่า | M02 |
| Boundary Value Analysis (BVA) | | ทดสอบค่าที่ขอบและติดขอบของช่วง | M02 |
| Decision table | | ตารางเงื่อนไข × ผลลัพธ์ ครอบคลุมทุก combination | M02 |
| State transition | | ทดสอบการเปลี่ยนสถานะ valid/invalid | M02 |
| Pairwise testing | | ครอบคลุมทุกคู่ของค่าพารามิเตอร์ด้วย case น้อยที่สุด | M02 |
| Statement coverage | | คำสั่งที่ test รันผ่าน ÷ คำสั่งทั้งหมด | M02 |
| Branch coverage | | ทางแยกที่ test รันผ่าน ÷ ทางแยกทั้งหมด ได้ 100% แล้ว statement ครบ 100% ด้วย | M02 |
| Exploratory testing | | เรียนรู้ ออกแบบ และรันไปพร้อมกัน ภายใต้ charter และ time-box | M02 |
| Regression testing | | ทดสอบซ้ำว่าส่วนเดิมยังไม่พังหลังการเปลี่ยนแปลง | M01 |
| Severity / Priority | | ความรุนแรงทางเทคนิค / ความเร่งด่วนทางธุรกิจ | M03 |
| Traceability (RTM) | | การโยง requirement ↔ test ↔ ผลลัพธ์ | M03 |
| Three-point estimation | | ประมาณ 3 ค่า: E = (a + 4m + b) ÷ 6 และ SD = (b − a) ÷ 6 | M03 |
| Test case prioritization | | จัดลำดับว่า test ใดรันก่อน ตามความเสี่ยง coverage หรือ requirement | M03 |
| TDD (Test-Driven Development) | | เขียน unit test ก่อนโค้ด: red, green, refactor | M04 |
| ATDD (Acceptance Test-Driven Development) | | ทีมเขียน test จาก acceptance criteria ก่อนพัฒนา | M04 |
| Retrospective | | ประชุมทบทวนหลังจบรอบเพื่อปรับวิธีทำงาน | M04 |
| Product risk / Project risk | | ความเสี่ยงต่อคุณภาพของสิ่งที่ส่ง / ความเสี่ยงที่งานจะไม่สำเร็จตามแผน | M20 |
| Test pyramid | | สัดส่วน unit > API > UI | M04 |
| Shift-left / Shift-right | | ทดสอบเร็วขึ้นในวงจร / ทดสอบและสังเกตใน production | M04 |
| Locator | | วิธีระบุ element บนหน้าเว็บ | M07 |
| Auto-waiting | | เครื่องมือรอให้ element พร้อมก่อนทำ action อัตโนมัติ | M09 |
| Web-first assertion | | assertion ที่ retry จนผ่านหรือ timeout | M09 |
| Page Object Model (POM) | | รูปแบบห่อหน้าเว็บเป็น class/keyword ที่สื่อเจตนา | M10, M15 |
| Fixture | | สิ่งที่ framework เตรียมให้ test และเก็บกวาดอัตโนมัติ | M10 |
| Flaky test | | test ที่ผลไม่คงที่ทั้งที่โค้ดและข้อมูลไม่เปลี่ยน | M17 |
| Contract testing | | ตรวจว่า API ตรงกับสัญญา (schema) ที่ตกลงกัน | M13 |
| IDOR / BOLA | | เข้าถึงข้อมูลของผู้อื่นได้โดยเปลี่ยน id | M13, M19 |
| Mutation testing | | ฝังความผิดในโค้ดเพื่อวัดว่า test จับได้หรือไม่ | M20 |
| Bug Mode | | โหมดของ ShopLab ที่เปิดบั๊กฝังไว้ 13 ตัว | ทุกโมดูล |
| Playwright | Playwright | เครื่องมือ browser automation ของ Microsoft | M09–M10 |
| Robot Framework | Robot Framework | framework แบบ keyword-driven บน Python | M11–M12 |
| Browser library | Browser library | Robot Framework library ที่ใช้ Playwright เป็น engine | M11 |
| SeleniumLibrary | SeleniumLibrary | Robot Framework library บน Selenium WebDriver | M11 |
| RequestsLibrary | RequestsLibrary | Robot Framework library สำหรับ HTTP | M13 |
| DatabaseLibrary | DatabaseLibrary | Robot Framework library สำหรับ SQL | M14 |
| TypeScript | TypeScript | ภาษาที่ใช้กับ Playwright ในหลักสูตร | M08 |
| JavaScript | JavaScript | | M08 |
| GitHub Actions | GitHub Actions | CI/CD ของ GitHub | M18 |
| OpenAPI | OpenAPI | มาตรฐานอธิบาย REST API | M13 |
| Given / When / Then | | บริบทก่อนเริ่ม / เหตุการณ์ที่เกิด / ผลที่คาดหวัง เป็นคำหลักของ Gherkin (REF-188) | M04 |
| BDD (Behaviour-Driven Development) | | วิธีทำงานที่ให้ทีมคุยกันด้วยตัวอย่างจริงก่อนเขียนโค้ด แล้วใช้ตัวอย่างนั้นเป็น test (REF-188) | M04 |
| Merge conflict | | สอง branch แก้ส่วนเดียวกันของไฟล์เดียวกัน Git จึงหยุด merge ให้คนเลือก (REF-175) | M06 |
| Virtual environment (venv) | | ชุด package ของ Python ที่แยกต่อโปรเจกต์ ลบแล้วสร้างใหม่ได้ และไม่เก็บเข้า Git (REF-176) | M06 |
| CORS | | กติกาที่ server ใช้บอก browser ว่าเว็บจาก origin อื่นใดอ่านข้อมูลของตนได้ (REF-180) | M07 |
| HttpOnly cookie | | cookie ที่ JavaScript ในหน้าเว็บอ่านไม่ได้ ช่วยลดความเสียหายจาก XSS (REF-179) | M07 |
| Promise / await | | ค่าที่จะได้ในอนาคต / คำสั่งที่รอจนค่านั้นมาหรือเกิด error (REF-181) | M08 |
| HAR file | | ไฟล์บันทึก request และ response ของหน้าเว็บ Playwright ใช้เล่นซ้ำเป็น mock ได้ (REF-172) | M10 |
| LEFT JOIN | | เก็บทุกแถวของตารางซ้าย ถ้าไม่มีคู่ทางขวาจะได้ NULL (REF-182) | M14 |
| ADR (Architecture Decision Record) | | บันทึกสั้น ๆ ของการตัดสินใจหนึ่งเรื่อง: บริบท ทางที่เลือก และผลที่ตามมา (REF-183) | M15 |
| Screenplay pattern | | รูปแบบที่เขียน test เป็น actor ทำ task ผ่าน ability แล้วถาม question (REF-184) | M15 |
| Stub / Mock | | ตัวแทนที่ตอบค่าตามที่เตรียมไว้ / ตัวแทนที่ตั้งความคาดหวังไว้ว่าต้องถูกเรียกอย่างไร (REF-186) | M16 |
| Async wait | | สาเหตุ flaky ที่พบบ่อยที่สุดในงานวิจัยของ Luo และคณะ: test ไม่รอผลของงานที่ทำแบบ async ให้เสร็จก่อนใช้ (REF-061) | M17 |
| Self-healing locator | | เครื่องมือเดา locator ใหม่เมื่อของเดิมพัง ต้องมีคนตรวจ เพราะอาจเลือกผิดหรือซ่อมไม่ได้ (REF-191) | M21 |
| STAR | | โครงคำตอบสัมภาษณ์: Situation, Task, Action, Result โดยเน้น Action มากที่สุด (REF-193) | M22 |
| ShopLab | ShopLab | เว็บฝึกของหลักสูตร | ทุกโมดูล |
| Test condition | | สิ่งที่ต้องทดสอบ ได้จาก test analysis (CTFL v4.0.1 §1.4.1) | Ch 2 |
| Product risk / Project risk | | ความเสี่ยงต่อคุณภาพของผลิตภัณฑ์ / ความเสี่ยงต่อการบริหารโครงการ | Ch 1 |
| First-run pass rate | | สัดส่วน test ที่ผ่านตั้งแต่รอบแรกโดยไม่อาศัย retry | Ch 16 |
| Golden dataset | | ชุดกรณีทดสอบระบบ AI ที่ผู้เชี่ยวชาญรับรองคำตอบหรือเกณฑ์แล้ว | Ch 19 |
| Facade | | pattern ที่รวมหลายขั้นตอนของระบบย่อยไว้หลัง method เดียว | Ch 7 |
| LoanLab | LoanLab | ระบบฝึกโดเมน Lending & Payment ใน `practice-app/` (หน้าเว็บ `/loanlab/`) — ระบบสมมติ ไม่ได้อ้างอิงธนาคารจริง | Ch 1, 2, 6, 8, 10, 12, 20 |
| Business date | | วันทำการปัจจุบันของระบบ (ไม่ใช่นาฬิกาเครื่อง) — ใน LoanLab เปลี่ยนเมื่อรัน EOD หรือผ่าน test hook | Ch 14, 20 |
| EOD (End-of-day) | | การประมวลผลสิ้นวันทำการ — ใน LoanLab คือ settlement แบบ T+1, reconciliation และเลื่อน business date | Ch 14, 20 |
| Reversal | | รายการย้อนกลับที่อ้างอิงรายการเดิมและคืนยอด — ใน LoanLab ทำได้ทั้งจำนวนหรือบางส่วน | Ch 2, 20 |
| Teardown | | ขั้นเก็บกวาดหลัง test ทำงานเสมอแม้ test ล้ม และทำครบทุก keyword แม้ตัวก่อนหน้าล้ม | M12 |
| Browser context | | หน้าต่าง browser ที่แยก cookie และ storage ของตัวเอง เปิดใหม่ต่อ test ได้เร็ว | M12 |
| Storage state | | ไฟล์ที่เก็บ cookie และ local storage ใช้เปิดหน้าแบบ login แล้ว ต้องเก็บเป็นความลับเหมือนรหัสผ่าน | M12 |
| Schema validation | | ตรวจรูปร่างและชนิดของ JSON เทียบกับสัญญา ไม่ได้ตรวจว่าค่าถูกตามกฎธุรกิจ | M13 |
| Uncaught exception | | error ใน JavaScript ที่ไม่มีโค้ดส่วนไหนจัดการ หน้าอาจยังดูปกติ | M17 |
| Docker image / container | | แม่แบบที่อ่านอย่างเดียว / โปรแกรมที่รันจากแม่แบบนั้นและมีไฟล์ของตัวเอง | M18 |
| Volume | | ที่เก็บข้อมูลของ Docker ที่อยู่ต่อแม้ลบ container | M18 |
| Health check | | คำสั่งที่ Docker เรียกซ้ำเพื่อดูว่าแอปพร้อมรับงานจริง ไม่ใช่แค่เปิดขึ้นมาแล้ว | M18 |

# Change Log

> รูปแบบต่อรายการ: **หัวข้อ/จุดที่แก้** · **เดิม → ใหม่** · **เหตุผล** · **อ้างอิง (REF-xxx)**
> ล่าสุดอยู่บนสุด

---

## 2026-12-28 — CL-045 · แทนชื่อโฟลเดอร์ของโปรเจกต์ต้นทางใน 7 ไฟล์

**ที่มา:** ผู้ใช้ — "ลบชื่อโฟลเดอร์ก่อน · แทนชื่อโฟลเดอร์ต้นทางใน 7 ไฟล์ เป็น commit ที่ 8 ไม่แก้ประวัติ Git"
**การตัดสินใจ:** ใช้คำว่า "โปรเจกต์ต้นทาง" / "source project" แทนทุกจุด · เก็บชื่อจริงไว้ใน `4. script folder/local/source-project.md` ซึ่ง Git ไม่เก็บ เพื่อให้กฎใน `CLAUDE.md` ยังชี้ได้ว่าหมายถึงโฟลเดอร์ไหน

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `CLAUDE.md` หัวข้อ Never | ระบุชื่อโฟลเดอร์จริง 3 จุด | "source project" + ที่เก็บชื่อจริง + ห้ามเขียนชื่อจริงในไฟล์ที่ Git เก็บ · ข้อยกเว้น `exercises/` และ `docs/` คงเดิม | repo เป็นสาธารณะ | – |
| 2 | `README.md` | "ไม่มีเนื้อหาจาก (ชื่อจริง)" | "ไม่มีชื่อหรือข้อมูลจริงจากโปรเจกต์ต้นทาง" | ข้อความเดิมไม่ตรงแล้ว หลังมีแบบฝึกและคู่มือที่ดัดแปลงตามข้อยกเว้น | INP-002, INP-003 |
| 3 | `docs/00-project-plan.md` (2 จุด), `project-context.md` | ไม่ใช้เนื้อหาใด ๆ จาก (ชื่อจริง) | เพิ่ม "ยกเว้นส่วนที่ผู้ใช้อนุญาตใน `CLAUDE.md`" | เช่นเดียวกับแถว 2 | – |
| 4 | `references.md`, `progress.md`, รายการเก่าในไฟล์นี้ (CL-026 ถึง CL-028 และก่อนหน้า) | ชื่อจริง | "โปรเจกต์ต้นทาง" / "source project" | เปลี่ยนเฉพาะชื่อ ใจความเดิม | – |
| 5 | `progress.md` | "not committed" / "ยังไม่ commit" | "committed" / "commit แล้ว" | งานทั้งหมด commit แล้วในชุดที่ 1–7 (416824b ถึง 4d4b540) | – |

**ตรวจ:** ค้นชื่อจริงในทุกไฟล์ที่ Git เก็บ · `run_all.py`
**ยังไม่ได้ทำ:** ประวัติ Git ยังมีชื่อเดิม (ผู้ใช้สั่งไม่แก้) · ยังไม่ push · สำเนาใน artifact ส่วนตัวบน claude.ai ยังเป็นฉบับก่อน CL-044

## 2026-12-28 — CL-044 · ตัดชื่อจริงที่เหลือออกจากคู่มือ 2 เล่ม สคริปต์ และ log

**ที่มา:** ผู้ใช้ — "ตรวจคู่มือก่อน" แล้ว "แก้ทั้งหมด · แทนชื่อคอลัมน์ เมนู และฟิลด์ พร้อมแก้สคริปต์กับ log ที่มีชื่อจริง ยังไม่ commit"
**สิ่งที่พบ:** อ่านข้อความของสำเนาทั้ง 2 เล่มครบ พบชื่อจากหน้าจอจริงที่ CL-040 ไม่ได้แทน ผล "เหลือ 0" ของ CL-040 ตรวจเฉพาะคำในรายการของสคริปต์ จึงไม่เห็น · สคริปต์กับ CL-040 มีชื่อจริงคู่กับชื่อสมมติ ใครอ่านก็ย้อนกลับได้
**การตัดสินใจ:** ไม่เขียนชื่อจริงในรายการนี้ บอกเพียงชนิดของคำ · คงคำทั่วไปที่ไม่ชี้ไปหาระบบใด (Customer Number, `account_number`, Interest Rate, ชื่อ key เช่น `account_details`) และ class ของ Element UI (`el-*`) ซึ่งเป็น library สาธารณะ · คงเนื้อหาเรื่อง VPN, SSO และเครื่อง tester ในบท 22 เพราะไม่มีชื่อองค์กรและเป็นบริบทที่ใช้สอน

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | คู่มือทั้ง 2 เล่ม: คอลัมน์ CSV | ชื่อคอลัมน์จริง 2 ชื่อ และตัวแปรที่ใช้ชื่อเดียวกัน | `Linked_Account_Number`, `rate_plan_code`, `linked_account_number` | CLAUDE.md ห้ามชื่อคอลัมน์จริง | INP-002, INP-003 |
| 2 | หน้าจอและเมนู | ชื่อจริง (เดิมแทนแค่รหัส) รวมชื่อไฟล์ test และ tag | Account Balance Overview, Account Profile View, Account List View, Customer Directory Search, Loan Rate Plan Search · เมนู Loan Services, Account Services, Account Search, Contact Details · `loan_services_tests.robot` | คนที่เคยใช้ระบบอาจจำได้ | INP-002, INP-003 |
| 3 | ปุ่ม แท็บ ฟิลด์ และค่า | ชื่อจริง | ปุ่ม Search · แท็บ Basic Summary, Details History · Linked Account Status, Pending Balance, Early Repayment, Staff ID, Home / Registered Branch, `H-Home Address`, `A-Active` | เช่นเดียวกัน · คงคู่ชื่อที่ชนกันไว้ เพื่อให้บทเรียนเรื่อง `contains()` กับ `starts-with()` ยังถูก | INP-002, INP-003 |
| 4 | class และ attribute ในตัวอย่าง XPath | ชื่อเฉพาะของแอปต้นทาง | `field_label`, `data-uid` | เช่นเดียวกัน | INP-002, INP-003 |
| 5 | แถบแจ้งด้านบนของคู่มือ | "ชื่อระบบ ชื่อธนาคาร รหัสเมนู และชื่อตัวแปร…" | "ชื่อระบบ ธนาคาร หน้าจอ เมนู ฟิลด์ คอลัมน์ และรหัส…" | ให้ตรงกับสิ่งที่แทนจริง | – |
| 6 | `4. script folder/sanitize_handbooks.py` | ตารางชื่อจริงอยู่ในไฟล์ · ตรวจเฉพาะรายการต้องห้ามที่เขียนแยก · พิมพ์ชื่อจริงบน console | ย้ายตารางไป `4. script folder/local/handbook-identifiers.json` · ทุกคำในตารางเป็นคำต้องห้ามอัตโนมัติ ทุกแบบของตัวพิมพ์และตัวคั่น · เพิ่มกฎทั่วไปที่ใช้ได้โดยไม่ต้องมีตาราง · พิมพ์แค่จำนวนที่แทน | ไม่ให้ repo สาธารณะมีตารางย้อนกลับ และไม่ให้คำที่แทนแล้วหลุดจากการตรวจ | – |
| 7 | `.gitignore` | – | `4. script folder/local/` | กันไม่ให้ commit ตารางชื่อจริง | – |
| 8 | CL-040 ในไฟล์นี้ (ที่มา และแถว 1) | รายชื่อคำจริงและ path ต้นฉบับ | บอกเพียงชนิดของคำ | log อยู่ใน repo สาธารณะ | – |
| 9 | CL-027 และ CL-028 ในไฟล์นี้ (บรรทัดการตรวจ) | คำค้นเป็นชื่อระบบและชื่อย่อธนาคาร | "ชื่อระบบ ชื่อธนาคาร…" | เช่นเดียวกัน | – |
| 10 | `4. script folder/README.md` แถว `sanitize_handbooks.py` | ยกรหัสเมนูและชื่อตัวแปรจริงเป็นตัวอย่าง | บอกชนิดของคำ และที่เก็บตาราง | เช่นเดียวกัน | – |

**ตรวจ:** สร้างสำเนาใหม่จากต้นฉบับ แทน 134 + 97 จุด เหลือ 0 · สำเนาเดิมเมื่อตรวจด้วยกฎใหม่พบ 274 จุด (นับซ้ำได้ เพราะหลายกฎจับคำเดียวกัน) · จำนวนและลำดับ HTML tag เท่าเดิมทั้ง 2 เล่ม · อ่านทุกบรรทัดที่เปลี่ยน · ลองวางคำต้องห้ามแบบต่าง ๆ แล้วจับได้ครบ · ค้นทุกไฟล์ที่ Git จะเก็บ เหลือเพียงชื่อโฟลเดอร์ของโปรเจกต์ต้นทาง · `run_all.py` 12/12 PASS
**ยังไม่ได้ทำ:** ยังไม่ commit · ชื่อโฟลเดอร์ของโปรเจกต์ต้นทางยังอยู่ใน 7 ไฟล์ที่ push แล้ว (รอผู้ใช้ตัดสินใจ) · สำเนาใน artifact ส่วนตัวบน claude.ai ยังเป็นฉบับก่อนแก้ · ไม่ได้เปิดดูหน้าคู่มือใน browser หลังแก้ · ตารางชื่อจริงมีอยู่ในเครื่องนี้เครื่องเดียว

## 2026-12-28 — CL-043 · แก้เนื้อหาตามผล audit AC-01 ถึง AC-13 ในโมดูลและ overview

**ที่มา:** ผู้ใช้ — "แก้ 13 จุดก่อน · แก้ AC-01 ถึง AC-13 ในโมดูลและ overview ยังไม่เพิ่มหัวข้อใหม่"
**การตัดสินใจ:** ใช้ข้อความที่เสนอไว้ใน audit report §3 หลังตรวจแหล่งซ้ำ · ไม่เขียนบทสอนใหม่ (เช่น วิธีเขียน worker fixture) · แก้ `README.md` ด้วยเพราะบอกเวอร์ชัน Python เดียวกัน · ปลดหัวข้อ AC-01..AC-13 ใน `exam_bank.py` ตามแนว CL-039 เพราะเหตุที่กันไว้หมดแล้ว แต่ไม่ได้เขียนข้อสอบใหม่

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| AC-01 | M01 §4 ตาราง test levels | 4 ระดับ: Unit/Component, Integration, System, Acceptance (UAT) | 5 ระดับ: แยก Component integration กับ System integration · ระบุว่า ShopLab ไม่มีระบบภายนอกจริง · รูปแบบของ acceptance testing 6 แบบ | CTFL กำหนด 5 ระดับ | REF-097 §2.2.1 |
| AC-02 | M01 §4 test types | Functional, Non-functional, Structural, Change-related | Functional, Non-functional, Black-box, White-box · confirmation/regression แยกเป็น "การทดสอบที่เกิดจากการเปลี่ยนแปลง" | CTFL แยกสองเรื่องนี้ และให้ตรงกับ M01b §0 | REF-097 §2.2.2, §2.2.3 |
| AC-03 | M01 §5 STLC | 6 ขั้น ไม่บอกที่มา | คงแผนภาพเดิม ระบุว่าเป็นแบบจำลองที่ใช้ในอุตสาหกรรม + เทียบกับ 7 กลุ่มกิจกรรมของ ISTQB | ISTQB ไม่ใช้คำว่า STLC (ค้นใน syllabus พบ 0 ครั้ง) | REF-097 §1.4.1 |
| AC-04 | M02 §5 ระดับความครอบคลุม | 0-switch → all invalid transitions → 1-switch | all states → valid transitions (0-switch) → all transitions · 1-switch เกินระดับ Foundation | ชื่อและลำดับเกณฑ์ตาม syllabus | REF-097 §4.2.4 |
| AC-05 | M11 §4 ลำดับตัวแปร | command line > variable file/section > ค่าใน resource | command line > Variable section > resource และ variable files (เท่ากัน ตัวที่ import ก่อนชนะ) · ตัวแปรที่ตั้งระหว่างรันทับใน scope ที่ตั้ง | ลำดับเดิมผิด | REF-106 |
| AC-06 | M12 §2 ชนิดของ argument | เป็น string เสมอ (ถ้าไม่มี type hint) | ค่าที่พิมพ์ตรง ๆ เป็น string · ตัวแปรคงชนิดจริง · แปลงตาม type hint หรือ default value | "เสมอ" ไม่จริง | REF-107 |
| AC-07 | M12 เฉลยข้อ 2 | `str` (Robot 4+ แปลงตาม type hint ให้ถ้ามี) | เงื่อนไขตาม AC-06 · Robot Framework 3.1+ | เวอร์ชันผิด | REF-107 |
| AC-08 | M12 §6 listener | `result.longname` | `result.full_name` + หมายเหตุเรื่องโค้ดเก่า | RF 7.0 เพิ่ม `full_name` มาแทน | REF-074 |
| AC-09 | M18 §5 cache | cache `~/.cache/ms-playwright` | ไม่ต้อง cache browser + เหตุผล + ผูก key กับเวอร์ชันถ้าจำเป็น | Playwright ไม่แนะนำ | REF-098 |
| AC-10 | M18 §3 จำนวน worker | ≈ จำนวน CPU core | เริ่ม 1 worker ต่อ job แล้วใช้ sharding · บอกว่า reference config ใช้ 2 และควรมี ADR | Playwright แนะนำ 1 ใน CI | REF-098 |
| AC-11 | overview §8, `README.md` | Python 3.10+ | Python 3.11+ · overview เพิ่มทางเลือก `robotframework-browser[bb]` | Browser library ต้องใช้ 3.11 ขึ้นไป | REF-109 |
| AC-12 | M17 §1 | มีแค่สูตร flaky rate | เพิ่ม passed / flaky / failed ของ Playwright และ First-run Pass Rate (ระบุว่าเป็นสูตรของหลักสูตร) | ผู้เรียนเห็นสถานะเหล่านี้ใน report แต่ไม่มีนิยาม | REF-102 |
| AC-13 | M10 §4 | storageState แถวเดียว · `.auth/admin.json` | แยกบัญชีเดียวร่วมกัน / หนึ่งบัญชีต่อ worker · `playwright/.auth/admin.json` + คำเตือนเรื่อง `.gitignore` | ขาดวิธีที่เอกสารแนะนำเมื่อ test แก้ state ฝั่ง server | REF-103 |
| 14 | `docs/02-master-curriculum.md` | ✏️ Fix 11 แถว · Open Items ข้อ 4 "ยังไม่ได้แก้" | ✅ Ready (แก้แล้ว) · ปรับความพร้อมของ Ch 1, 2, 10, 11, 15 ตามแถวที่เหลือ · ปิดข้อ 4 · 3.A, 10.D, 11.C, 15.F เปลี่ยน "ต้องแก้" / "แทนประโยคใน M…" เป็น "ตรงกับ M…" | สถานะเดิมไม่จริงแล้ว | — |
| 15 | audit report §3 (ประโยคนำ) | "ยังไม่ได้แก้ในไฟล์ module" | "แก้ครบแล้ว" พร้อมเลข CL · ตารางคงเดิม | เช่นเดียวกัน | — |
| 16 | `exam_bank.py` `EXCLUDED_TOPICS`, `final-exam/README.md` | กัน AC-01..AC-13 และ Ch 19 | เหลือ Ch 19 | โมดูลแก้แล้ว ข้อสอบจึงไม่ขัดกับเนื้อหา | — |
| 17 | `fact-check-verdicts.csv`, `references.md` | — | 13 กฎใหม่ (verified 12 · internal 1) · วันที่อ่านซ้ำของ REF-097, 098, 102, 103, 106, 107, 109 · หมายเหตุ REF-074 | ข้อความใหม่ต้องมีผลตรวจ | — |

**วัดผลจริง (RF 7.5.1, Browser 21.0.0):** ลำดับตัวแปรตรงกับ AC-05 รวมกรณี "import ก่อนชนะ" · `Show  5  discount=100  flag=True` ได้ `str, int, bool` และ `${5}` ได้ `int` · `result.full_name` ใช้ได้
**ตรวจ:** `run_all.py` 12/12 PASS · content map ✅ 135 · ✏️ 0 · คลังข้อสอบ 90 ข้อ 0 error · fact-check todo 53 เท่าก่อนแก้ · เทียบกับต้นฉบับทุกไฟล์แล้ว เปลี่ยนเฉพาะจุดในตาราง · ค้นซ้ำไม่พบข้อความเดิมในโมดูล overview และ README · ระหว่างทางเคยใส่คำว่า re-read ไว้หน้า "verified" ใน `references.md` ทำให้สคริปต์อ่านสถานะ REF ไม่ออก (todo เพิ่ม 12 ข้อ) แก้ลำดับแล้ว
**ยังไม่ได้ทำ:** ยังไม่ commit · ไม่ได้รันชุด Playwright/Robot/Newman เพราะไม่ได้แก้โค้ด test · ยังไม่มี ADR เรื่อง 2 workers · ยังไม่มีข้อสอบในหัวข้อ AC-01..AC-13 · `tests/robot/solutions/workbook/listeners/ResultSummary.py` ยังใช้ `longname` (รันได้ใน 7.5.1) · artifact ของเว็บผู้เรียนยังเป็นฉบับก่อนแก้

## 2026-12-21 — CL-042 · Robot ทีละขั้น: เพิ่มขั้น `--dryrun` (บท 05) และกล่อง "อ่านต่อในคู่มือช่าง" ท้ายทุกบท

**ที่มา:** ผู้ใช้ — "เพิ่มขั้น --dryrun ในบท 04 หรือ 05 และเพิ่มช่อง "อ่านต่อในคู่มือช่าง" ท้ายแต่ละบท" (ต่อจากการเทียบ Robot ทีละขั้นกับคู่มือช่าง 22 บท + Field Manual 11 หัวข้อ ซึ่งพบว่ายังไม่สอน `--dryrun` และยังไม่ลิงก์ไปคู่มือ)
**การตัดสินใจ:** ใส่ใน **บท 05** ไม่ใช่ 04 เพราะ dry run มีประโยชน์ที่สุดตอนมีหลายไฟล์ (จับรอยต่อ: path ของ Resource, ชื่อ keyword ข้ามไฟล์, จำนวน argument) และบท 05 มีกรณี path ผิดอยู่แล้ว · วางกล่องอ่านต่อ **หลังสรุป** เพื่อให้ทำบทให้รันผ่านก่อนแล้วค่อยอ่านคู่มือ · ทุกคำอธิบายในกล่องตรวจกับเนื้อหาบทนั้นของสำเนาใน `docs/site/handbook/` แล้ว

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | บท 05 ขั้นที่ 5 (ใหม่) | ขั้นที่ 5 — รัน | ขั้นที่ 5 — ตรวจก่อนรันด้วย `--dryrun` (คำสั่ง, ตรวจอะไร/ไม่ทำอะไร, ตาราง 4 แบบที่ทำให้พังพร้อมข้อความจริง, "dry run ผ่าน ≠ test ผ่าน", นิสัย แก้ → dryrun → รันจริง) · ขั้นที่ 6 — รันจริง · เพิ่มเป้าหมายข้อ 4, ช่องตรวจตัวเอง, บรรทัดสรุป · ⏱ 75 → 90 นาที | Field Manual หัวข้อ 5 และคู่มือช่างบท 14 ให้ dry run ก่อนรันจริง แต่ Robot ทีละขั้นยังไม่สอน | REF-021 (§3.5.6) |
| 2 | บท 09 ตรวจโปรเจกต์ของตัวเอง | `robot --outputdir results tests` ผ่าน | `robot --dryrun ... tests` ผ่าน แล้วรันจริงผ่าน | ให้นิสัยจากบท 05 ติดไปถึงบทสรุป | — |
| 3 | บท 01–09 ท้ายบท | ไม่มี | `## 📖 อ่านต่อในคู่มือช่าง` 2–4 ลิงก์ต่อบท ไปบท/หัวข้อที่ตรงกัน (`#c2`…`#c22`, `#s1`…`#s7`) + หมายเหตุว่าคู่มือใช้ SeleniumLibrary/CoreApp ชื่อ keyword ต่างกัน (`Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) | ผู้ใช้ขอ · เชื่อมการลงมือทำกับหนังสืออ้างอิง | INP-002, INP-003 |
| 4 | กล่องอ่านต่อ (แก้ก่อนส่ง) | ร่างแรก | แก้ 5 คำอธิบายที่ไม่ตรงต้นฉบับ: c3 ไม่มีเรื่องต่อบรรทัด → "การ escape"; s4 ไม่มี `${TEST NAME}` → `${OUTPUT DIR}` `${/}`; c11 ไม่ได้ห้าม Sleep → "เมื่อไรใช้ Sleep ได้ (ต้องเขียนเหตุผล)"; c7/c10 ปรับให้ตรงเนื้อหา; Field Manual 8 ไม่มีตารางเทียบ keyword → "อธิบายว่าเป็นชั้นคุม browser คนละตัว" | ห้ามอ้างว่าแหล่งพูดสิ่งที่ไม่ได้อ่าน (CLAUDE.md) | INP-002, INP-003 |
| 5 | `docs/robot-step-by-step/README.md` | — | หัวข้อ "ใช้คู่กับคู่มือช่าง": ตารางเทียบรูปแบบ, library, โครงโฟลเดอร์ และเรื่องที่มีแค่ฝั่งใดฝั่งหนึ่ง | ตอบคำถามผู้ใช้ "เนื้อหาใกล้เคียงกันหรือไม่" ไว้ในเอกสาร | INP-002, INP-003 |
| 6 | `audit_structure.py --rsb` | ไม่ตรวจกล่องนี้ | บังคับให้มีกล่องในทุกบท และตรวจว่า `#anchor` ทุกตัวมีอยู่ในไฟล์คู่มือ (พิสูจน์: เปลี่ยน `#c9` → `#c99` → "no #c99 in robot-framework-handbook.html") | กันลิงก์เสียเมื่อคู่มือถูกสร้างใหม่ | — |
| 7 | `build_course_site.py` `check()` | ตรวจแค่ว่าไฟล์ handbook มีอยู่ | ตรวจ `handbook/*.html#anchor` ว่ามี id นั้นจริง (พิสูจน์ด้วย `#c99` → 1 problem) | ลิงก์ในเว็บใช้ไฟล์เดียวกัน | — |
| 8 | บท 07 กล่องอ่านต่อ | "ที่ที่" | "จุดที่" | Text lint DUP-TH | — |

**วัดผลจริง (RF 7.5.1, step05 ในโฟลเดอร์ทดลอง):** dry run สะอาด 3/3 ใน 1.7 วินาที (รันจริง 3.5 วินาที) · พิมพ์ `Submit Credential` → "No keyword with name 'Submit Credential' found. Did you mean: login_page.Submit Credentials" rc 1 · argument เกิน → "expected 1 argument, got 2." · path `resource/` → `[ ERROR ] ... does not exist.` rc 3 · locator `id=usernameX` → dry run **ผ่าน** · step08 dry run ทั้งโฟลเดอร์ 9/9
**User Guide:** agent ยืนยันหัวข้อ "3.5.6 Dry run" จากสารบัญของหน้า 7.5.1 แต่เนื้อหาในหัวข้อได้มาเป็นสรุป ไม่ใช่ตัวบท บทเรียนจึงอ้าง §3.5.6 เป็นที่อ่านเพิ่ม และพฤติกรรมทั้งหมดอิงจากการรันจริง
**ตรวจ:** `run_all.py` 12/12 PASS · `--rsb` 9 บท 0 ปัญหา · เว็บ 0 problem(s), ลิงก์ไปคู่มือ 24 ลิงก์ · ตรวจในเบราว์เซอร์ (ขั้นที่ 5 และกล่องอ่านต่อของบท 05) · fact-check todo 53 · artifact อัปเดตเป็น `1797796729-f2ef` (ครั้งแรก conflict เพราะ artifact มีไฟล์ handbook เพิ่มจากงาน CL-040 จึงส่งใหม่บนเวอร์ชันล่าสุด แตะแค่ `index.html`)
**ยังไม่ได้ทำ:** ยังไม่ commit · ไม่ได้คลิกทุกลิงก์ในเบราว์เซอร์ (ตรวจด้วยสคริปต์ว่า anchor มีอยู่จริงแทน)

## 2026-12-21 — CL-041 · ภาคเสริมใหม่ "Robot Framework ทีละขั้น" (9 บท + เฉลยรันได้ทุกบท)

**ที่มา:** ผู้ใช้ — "Robot Framework อยากให้ทำเนื้อหาที่มีละเอียดเพิ่ม สอนทำทีละขั้นตอน อธิบาย และสอนวิธีการแบ่งไฟล์ โฟลเดอร์การใช้งาน"
**การตัดสินใจ (Claude ตัดสินตาม memory "delegated design decisions"):** ทำเป็นภาคเสริมแยก ไม่ยัดลง M11/M12 เพราะ M11–M12 เป็นแบบอ้างอิงที่ครอบคลุมกว้าง ส่วนผู้เรียนขอ "ทีละขั้น" ซึ่งต้องเดินโปรเจกต์เดียวต่อเนื่องจากไฟล์เดียวไปจนแบ่งไฟล์/โฟลเดอร์ · ทุกบทมี snapshot ที่รันได้ (`tests/robot-step-by-step/stepNN/`) และโค้ดในบทเรียนต้องตรงกับไฟล์ snapshot ทุกตัวอักษร (ตรวจด้วยสคริปต์) เพื่อไม่ให้สิ่งที่ผู้เรียนคัดลอกต่างจากสิ่งที่รันจริง · ใช้ Browser library + `channel=chrome` (ไม่ดาวน์โหลด browser ของ Playwright) · ใน Bug Mode บอกเฉพาะบั๊กเรียงราคา บั๊กที่เหลือไม่เปิดเผย (กันสปอยล์ capstone)

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/robot-step-by-step/` (ใหม่) | ไม่มี | README + 9 บท: 01 test แรก/return code · 02 ตัวแปรและ keyword · 03 test แรกบน ShopLab · 04 locator เป็นตัวแปร, keyword, tag · 05 แยก resource file · 06 แยกโฟลเดอร์ + `__init__.robot` · 07 variable file, env, argument file · 08 Python library + `Test Template` + พิสูจน์ด้วย Bug Mode · 09 ตาราง "ไฟล์นี้ควรอยู่ที่ไหน" ข้อห้าม และทางไปโครง 5 ชั้นของ M12 · ทุกบท: เป้าหมาย → ทำไม → ขั้นที่ N → ผิดบ่อย → ตรวจตัวเอง → แบบฝึก (+เฉลยใน `<details>`) → สรุป | ผู้ใช้ขอเนื้อหาทีละขั้นพร้อมวิธีแบ่งไฟล์/โฟลเดอร์ | REF-021, REF-022 |
| 2 | `tests/robot-step-by-step/step01–08/` (ใหม่) | ไม่มี | โปรเจกต์ snapshot ต่อบท (step08: 9 tests, `libraries/price_tools.py`, `tests/03__categories.robot`) + `.gitignore` ต่อ snapshot | ให้ผู้เรียนเทียบงานตัวเองกับเฉลยที่รันผ่านจริง | — |
| 3 | `4. script folder/audit_structure.py` | มีโหมด modules / master / `--vhw` / `--plan` | เพิ่ม `--rsb`: ทุกบทมีหัวข้อมาตรฐาน (บท 09 เป็นบทสรุปจึงตรวจเฉพาะเป้าหมาย/แบบฝึก/เฉลย), มีโฟลเดอร์ step ครบ, และทุก code block ที่นำด้วย ไฟล์ `tests/robot-step-by-step/...` ต้องเท่ากับไฟล์นั้น · พิสูจน์แล้วว่าจับได้: แก้ `${DISCOUNT}` 10→15 ใน snapshot → "line 95: code differs" แล้วคืนค่า | กันบทเรียนกับโค้ดเฉลยเดินห่างกันเมื่อแก้ทีหลัง | — |
| 4 | `4. script folder/run_all.py`, `4. script folder/README.md` | ไม่มีขั้นนี้ | เพิ่มขั้น "Structure audit (Robot step-by-step lessons vs snapshots)" และคำอธิบาย `--rsb` | ตรวจทุกครั้งที่รันชุดตรวจ | — |
| 5 | `4. script folder/build_course_site.py` | track เสริมมีแค่ VHW | `TRACKS` รองรับ `rsb` (kicker, pager, นับบทที่จบ) · M11/M12 มีลิงก์ไป rsb · ชื่อบทที่มี `` `code` `` แสดงเป็น `<code>` ใน h1 และตัด backtick ออกจาก sidebar/pager/ชื่อแท็บ | ให้ track ใหม่อยู่ในเว็บผู้เรียนเหมือน VHW · ชื่อบท 06 เดิมจะโชว์ backtick ดิบ | — |
| 6 | `4. script folder/templates/course_site.html` | ไม่มีการ์ด | การ์ดหน้าแรก "Robot Framework ทีละขั้น" | ทางเข้าจากหน้าแรก | — |
| 7 | `docs/01-course-overview.md` §3, §7 | ไม่มีแถว | แถวภาคเสริม Level 3 "Robot ทีละขั้น … 10 ชม. P1" · หมายเหตุ §7 "Robot ทีละขั้น (10 ชม.) ก่อนหรือคู่กับสัปดาห์ 7" | ภาคเสริมไม่นับใน 158 ชม. หลัก (`--plan` ยังผ่าน) | — |
| 8 | M11 (กล่องก่อน 🏋️), M12 §1 (ก่อน "โค้ดนี้ควรไปอยู่ไฟล์ไหน"), `docs/exercises/README.md`, `docs/exercises/robot/README.md` | ไม่มีลิงก์ | ลิงก์ไปภาคเสริมนี้ | ผู้เรียนที่เปิด M11/แบบฝึกเจอทางเริ่มจากศูนย์ | — |
| 9 | `.gitignore` | — | `tests/robot-step-by-step/workspace/`, `**/results/`, `**/playwright-log.txt` | ไม่ให้งานผู้เรียนและผลรันเข้า Git | — |
| 10 | `2. reference folder/references.md` REF-021, REF-022 | Used in: M11, M12… | เพิ่ม "Robot ทีละขั้น (CL-041)" + หมวดของ User Guide 7.5.1 ที่อ่านซ้ำ (2.1.3, 2.1.6, 2.2.6, 2.2.8, 2.4.2–2.4.3, 2.5.2, 2.6.3, 2.6.5, 2.8.1–2.8.2, 3.1.3, 3.1.4, 3.2.1) และ source Browser 21.0.0 (Fill Secret docstring, `headless: bool`) | ที่มาของข้อเท็จจริงในบทเรียน | REF-021, REF-022 |
| 11 | `1. memory folder/fact-check-verdicts.csv` | — | 34 กฎใหม่สำหรับข้อความในบทเรียน (verified 26 · skip 7 · internal 1) · todo กลับเป็น 53 | ข้อความที่อ้าง User Guide ตรวจกับหน้า 7.5.1 และรันจริง | REF-021, REF-022 |

**วัดผลจริงบนเครื่องนี้ (RF 7.5.1, Browser 21.0.0, Python 3.13, Chrome channel):**
- step01 hello 3/3 rc 0 · mistakes 0/2 rc 2 · step02 5/5 · step03 1/1 · step04 3/3 (`--exclude negative` → 1) · step05 3/3 · step06 6/6 (`--suite catalog` → 3, `--include smoke` → 2) · step07 `--argumentfile args/ci.args` 6/6 + `xunit.xml` · step08 9/9 rc 0
- เฉลยแบบฝึกที่รันแล้ว: L01 Should Start With ผ่าน · L02 ภาษี 7% (100→107) ผ่าน · L03 test ปุ่ม login ผ่าน (2/2) · L06 เปลี่ยนชื่อเป็น `00__catalog` → Catalog รันก่อน ชื่อ suite ไม่เปลี่ยน · L06 `Test Tags ui` ใน `__init__` → `--include ui` ได้ 6 · L08 ย้าย `Open Catalog` + เพิ่ม fashion/sports 5/5 + เรียงราคามากไปน้อย (`price_desc` ยืนยันใน `practice-app/public/index.html`) → 12/12
- ข้อความ error ที่ยกในบทเรียนคัดจากผลรันจริง (single space, `1 + 1`, `2 != 2.0`, `--include nosuchtag` rc 252, path resource ผิด rc 3, `Library '..\libs\nope.py' does not exist.`, `Fill Secret` + `${PASSWORD}` ValueError)
- Bug Mode: step08 rc 4 · test เรียงราคา fail ด้วย "ราคาลำดับที่ 7 (1350.0) น้อยกว่าลำดับที่ 6 (12900.0)" · reset แล้ว `bugMode:false`
- เปลี่ยนชื่อ test เรียงราคาเป็น "Prices Go Up When Sorted By Price" (ชื่อเดิม "Cheapest Product Comes First…" ไม่ตรงกับสิ่งที่ตรวจ ซึ่งคือทั้งรายการเรียงขึ้น)
- `run_all.py` 12/12 PASS · `audit_structure --rsb` 9 บท 0 ปัญหา · `build_course_site` 0 problem(s), หน้า rsb ครบ (ตรวจในเบราว์เซอร์: บท 06 และการ์ดใน Level 3) · artifact เว็บคอร์ส อัปเดตเป็นเวอร์ชัน `1797796058-68c1` (ยังเป็น private)

**ยังไม่ได้ทำ / ข้อจำกัด:** ยังไม่ commit · ไม่ได้ทดสอบบน macOS/Linux (คำสั่งในบทเรียนเขียนสำหรับ PowerShell) · ไม่ได้ลอง `rfbrowser init` แบบดาวน์โหลด browser (ต้องขออนุญาตก่อน) · เวลาเรียน 10 ชม. เป็นค่าประมาณจากผลรวม ⏱ ของแต่ละบท ยังไม่ได้วัดกับผู้เรียนจริง

## 2026-12-21 — CL-040 · ลิงก์คู่มือช่าง Robot Framework 2 เล่มจากเว็บคอร์ส (ฉบับตัดตัวระบุ)

**ที่มา:** ผู้ใช้ถามว่า handbook (22 บท) และ Field Manual (11 หัวข้อ) อยู่ไหน และทำไมไม่อยู่ในหน้า QA Automation Academy — "ต้องการให้สามารถลิงไป handbook ได้"
**สาเหตุที่ไม่เคยอยู่ในเว็บ:** (1) ต้นฉบับอยู่นอก repo (`robot-framework-handbook.html` และ `robot-framework-field-manual.html` ในเครื่องผู้ใช้) ตัวสร้างเว็บอ่านเฉพาะ `docs/*.md` (2) ต้นฉบับมีตัวระบุของโปรเจกต์ต้นทาง (ชื่อระบบ ชื่อธนาคาร รหัสเมนู ชื่อตัวแปร ชื่อ Jenkins node) ซึ่ง CLAUDE.md ห้ามนำเข้าคอร์สก่อนตัดออก (3) CL-029 ตัดสินให้ใช้เพียงโครงบทและเขียนตัวอย่างใหม่บน ShopLab/LoanLab

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `4. script folder/sanitize_handbooks.py` (ใหม่) | ไม่มี | ทำสำเนาทั้ง 2 เล่มลง `docs/site/handbook/` แทนตัวระบุด้วยชื่อสมมติ (CoreApp, Payee, 9000xx, `COREAPP_*`, `coreapp-desktop`, `app-ui-tests`) เพิ่มแถบแจ้ง + ลิงก์กลับเว็บ แล้วสแกนหาสิ่งที่หลุด exit 1 ถ้าเจอ · ผลรอบแรก: handbook 50 จุด, field manual 28 จุด · หลังอ่านข้อความทั้งหมดของสำเนา (subagent อ่านครบ 556 + 177 บรรทัด) เพิ่มกฎอีก 11 ชนิด: ชื่อคอลัมน์ ชื่อ environment ชื่อ error class ค่า id และ class ในหน้าเว็บ รหัส error ชื่อโมดูล ชื่อฟิลด์ รหัสเคส และเลข report (รายการจริงอยู่ในไฟล์ที่ Git ไม่เก็บ ดู CL-044) · ผลสุดท้าย: handbook 75 จุด, field manual 47 จุด, เหลือ 0 | ตัดตัวระบุก่อนเข้าคอร์สตาม CLAUDE.md ด้วยสคริปต์ที่รันซ้ำได้เมื่อต้นฉบับเปลี่ยน | INP-002, INP-003 |
| 2 | `build_course_site.py` + `mdsite.py` | ลิงก์ไปไฟล์นอก `docs/*.md` แสดงเป็นชื่อไฟล์ (ไม่กดได้) | ลิงก์ชนิดใหม่ `local` ไปไฟล์ใน `docs/site/handbook/` · การ์ด "คู่มืออ้างอิง Robot Framework" ในหน้าแรก · 2 รายการในกล่อง "แบบฝึกของบทนี้" ของ M11 และ M12 · ตรวจว่าไฟล์ที่ลิงก์มีจริง | ผู้ใช้ต้องการกดไปคู่มือได้จากเว็บ | – |
| 3 | `templates/course_site.html` | ไม่มีส่วนคู่มือ · meta `claude:search` ไม่กล่าวถึง | เพิ่มหัวข้อ "คู่มืออ้างอิง Robot Framework" ก่อน "ตัวช่วยระหว่างเรียน" · meta เพิ่ม "คู่มืออ้างอิง Robot Framework 2 เล่ม" | เหมือนข้อ 2 | – |
| 4 | `docs/exercises/robot/workbook.md` บรรทัด 3 | ``**คู่มือช่าง Robot Framework** (`robot-framework-handbook.html`, 22 บท) และ **คู่มือช่าง ภาค 2 · Field Manual** (`robot-framework-field-manual.html`, 11 หัวข้อ)`` | ชื่อทั้งสองเป็นลิงก์ไป `../../site/handbook/…` (ชื่อไฟล์ถูกตัดออกจากวงเล็บ) | ให้กดจากหน้า Workbook ได้ | – |
| 5 | `docs/exercises/robot/README.md` บรรทัด 5 | ``ใช้คู่กับคู่มือ Robot Framework 22 บท (`robot-framework-handbook.html`) และ M11–M12`` | ``ใช้คู่กับ [คู่มือช่าง Robot Framework](…) (22 บท), [Field Manual](…) (11 หัวข้อ) และ M11–M12`` | เดิมไม่กล่าวถึง Field Manual และกดไม่ได้ | – |
| 6 | `run_all.py`, `4. script folder/README.md` | – | เพิ่มขั้น "Handbook copies" (`sanitize_handbooks.py --check-only`) และแถวอธิบายสคริปต์ | ให้ตรวจซ้ำทุกครั้งที่รันชุดตรวจ | – |
| 7 | artifact "QA Automation Academy" | ไฟล์เดียว `index.html` | เพิ่มไฟล์ `handbook/robot-framework-handbook.html`, `handbook/robot-framework-field-manual.html` (version 1797796121-011e, sha256 ตรงกับสำเนาในเครื่อง) · `index.html` ที่มีลิงก์ทั้ง 5 จุดถูก publish ไปแล้วโดย session อื่นที่ build จากไฟล์ที่แก้ในรอบนี้ (version 1797796058-68c1) — ตรวจแล้วว่าแต่ละจุดมีครั้งเดียว | ให้ลิงก์ในหน้าเว็บเปิดไฟล์ที่อยู่ข้างกันได้ | – |

**Verification:** `sanitize_handbooks.py --check-only` 0 · `build_course_site.py` 0 problem · เปิดเว็บใน browser (http.server ที่ 127.0.0.1): การ์ดหน้าแรก → handbook เปิดได้ แถบแจ้งแสดง → "กลับ" กลับหน้าแรก · Field Manual เปิดได้ · ยังไม่ได้ลองใน claude.ai (ไม่ได้ล็อกอินใน browser ของ Claude) และบนมือถือ

**ไม่ได้แก้:** เนื้อหาของคู่มือนอกจากการแทนชื่อ · ตัวอย่างในคู่มือยังเป็นโค้ดของระบบต้นทาง (ชื่อสมมติแล้ว) ไม่รันกับ ShopLab — แถบด้านบนของแต่ละเล่มบอกผู้เรียนให้ฝึกกับ ShopLab/LoanLab

---

## 2026-12-21 — CL-039 · ปลดหัวข้อ "ชั่วโมงเรียน" (AC-14) ออกจากรายการที่คลังข้อสอบ Final กันไว้

**ที่มา:** ผู้ใช้ "ปลดหัวข้อชั่วโมงเรียนใน exam_bank ด้วย" — AC-14 แก้ครบแล้วใน CL-037 (หัวข้อ §3) และ CL-038 (แผน §7)

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `4. script folder/exam_bank.py` `EXCLUDED_TOPICS` | `"AC-14 course hours": r"ชั่วโมง",` | (ลบ) | เนื้อหาตรงกันแล้ว ข้อสอบเรื่องชั่วโมงเรียนไม่ขัดกับที่ผู้เรียนอ่าน | audit AC-14 |
| 2 | เช่นเดียวกัน comment เหนือรายการ | `Topics that wait for audit corrections AC-01..AC-14` | `... AC-01..AC-13` + บรรทัด "AC-14 (course hours) was applied in CL-037/CL-038 and is no longer excluded." | ให้ตรงกับรายการ | — |
| 3 | `docs/instructor/final-exam/README.md` บรรทัด 26 | `**AC-01..AC-14** ... storageState, ชั่วโมงเรียน)` | `**AC-01..AC-13** ... storageState)` + `(AC-14 ชั่วโมงเรียน แก้แล้วใน CL-037/CL-038 จึงออกข้อได้)` | เอกสารผู้สอนตรงกับ script | — |

**ผลตรวจ:** `exam_bank.py check` 90 ข้อ · 0 errors · 0 warnings (คลังตอนนี้ไม่มีข้อที่มีคำว่า "ชั่วโมง" อยู่แล้ว การปลดจึงไม่เปลี่ยนผลของข้อเดิม แค่อนุญาตให้เพิ่มข้อใหม่ในหัวข้อนี้ได้) · `run_all.py` ผ่าน 10/10 · fact-check todo 53
**ยังไม่ได้ทำ:** ยังไม่ได้เขียนข้อสอบเรื่องชั่วโมงเรียน · AC-01..AC-13 ยังกันอยู่ตามเดิม

---

## 2026-12-21 — CL-038 · แผนการเรียน §7 ของภาพรวมหลักสูตร: 12 สัปดาห์ (144 ชม.) → 14 สัปดาห์ (170 ชม.)

**ที่มา:** ผู้ใช้ "Rework the plan" (ส่วนที่เหลือของ audit AC-14 หลัง CL-037)
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):**
1. คงภาระ ~12 ชม./สัปดาห์ แล้วเพิ่มเป็น 14 สัปดาห์ (170 ÷ 12 ≈ 14) แทนการคง 12 สัปดาห์แล้วเพิ่มเป็น ~14 ชม./สัปดาห์ เพราะหัวข้อ part-time ~12 ชม. เป็นสิ่งที่ผู้เรียนวางแผนชีวิตไว้ และแผนเดิมบางสัปดาห์หนักถึง 20 ชม. (สัปดาห์ 4: M07 + M08 + SA2; สัปดาห์ 11: M19 + M20 + M21)
2. แต่ละสัปดาห์ 10–14 ชม. · แบ่งโมดูลข้ามสัปดาห์ 4 โมดูล (M07, M12, M15, M22) และบอกชั่วโมงของแต่ละส่วนในวงเล็บ ให้ตรวจด้วย script ได้
3. วาง SA ตามตำแหน่งในตาราง §3 (SA4 หลัง M19) — แผนเดิมวาง SA4 ไว้สัปดาห์ 10 ก่อน M19 ซึ่งขัดกับ §3
4. ผลงานที่ต้องส่งอ้าง Lab ที่มีจริง (ตรวจจากหัวข้อ `## 🧪 Lab` ของโมดูล) · ภาคเสริมอยู่นอกแผน พร้อมบอกช่วงที่ควรเรียน

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/01-course-overview.md` §7 หัวข้อ | `แผนการเรียน 12 สัปดาห์ (part-time ~12 ชม./สัปดาห์)` | `แผนการเรียน 14 สัปดาห์ (part-time ~12 ชม./สัปดาห์ · รวม 170 ชม.)` | 12 × 12 = 144 ไม่พอ 170 | ตรวจภายใน (audit AC-14) |
| 2 | §7 ตาราง | 3 คอลัมน์ 12 แถว (เช่น `| 4 | M07, M08 | Locator challenge · **SA2** |`) | 4 คอลัมน์ (+ ชม.) 14 แถว 12+12+13+14+10+10+12+12+13+10+13+13+13+13 = 170 (เช่น `| 4 | M07 (ต่อ 4 ชม.), M08 | 14 | ... |` และ `| 5 | SA2, M09 | 10 | **SA2** · ... |`) | ทุกสัปดาห์อยู่ใกล้ ~12 ชม. ตามหัวข้อ | — |
| 3 | §7 ใต้ตาราง (ใหม่) | — | 3 ข้อ: ที่มาของ ชม., ภาคเสริมอยู่นอกแผน (M01b หลังสัปดาห์ 2, Workbook คู่สัปดาห์ 7–8, Very Hard Way หลังสัปดาห์ 10), เรียน ~8 ชม./สัปดาห์ ≈ 21 สัปดาห์ | ผู้เรียนรู้ว่าภาคเสริมไปอยู่ตรงไหน | — |
| 4 | `4. script folder/audit_structure.py` | — | + `--plan`: ทุกโมดูลหลักและ SA ใน §3 อยู่ในแผนครบ ชม. ตรงกัน, ชม. รายสัปดาห์ = ผลรวมส่วนย่อย, ตัวเลขในหัวข้อ §3/§7 ตรงตาราง, แต่ละสัปดาห์ไม่ห่างจากภาระที่ประกาศเกิน 3 ชม., Lab ที่อ้างมีจริง | workflow ข้อ 2 — กันตัวเลขกลับมาไม่ตรงอีก | — |
| 5 | `4. script folder/run_all.py`, `README.md` | — | + ขั้น "Weekly plan vs module hours" และคำอธิบาย `--plan` | — | — |
| 6 | `4. script folder/templates/course_site.html` การ์ด "รายละเอียดหลักสูตร" | `แผน 12 สัปดาห์` | `แผน 14 สัปดาห์` | ตรงกับเอกสาร | — |
| 7 | `docs/site/index.html` + artifact https://claude.ai/artifact/2ANrjupUNJMJ42m2dDvjUE (version 1797793699-8780, ส่วนตัว) | — | สร้างใหม่ | — | — |

**ผลตรวจ:** `audit_structure.py --plan` 0 ปัญหา (14 สัปดาห์ · 170 ชม. = 158 + SA 12) · ทดสอบว่าตัวตรวจจับได้จริง: ไฟล์ overview ใน HEAD (ไม่มีคอลัมน์ ชม.) → exit 1; สำเนาที่แก้ M10 เป็น 6 ชม. และอ้าง Lab 16.9 → 4 ปัญหา exit 1 · `run_all.py` ผ่าน 10/10 · fact-check todo 53 เท่าเดิม (แถวแผนเข้ากฎ skip "Course design" เดิม) · ดูในเว็บ: ตาราง §7 แสดงครบ ไม่มี scroll แนวนอนที่ 790px
**ยังไม่ได้ทำ:** `exam_bank.py` ยังกันหัวข้อ "AC-14 course hours" และ `docs/instructor/final-exam/README.md` ยังบอกว่า AC-14 รอแก้ — AC-14 แก้ครบแล้ว ปลดได้ถ้าต้องการออกข้อสอบเรื่องชั่วโมงเรียน (ไม่ได้ปลด เพราะเป็นการตัดสินใจเรื่องข้อสอบ) · audit report คงไว้เป็นบันทึกเดิม

---

## 2026-12-21 — CL-037 · ชั่วโมงเรียนในหัวข้อ §3 ของภาพรวมหลักสูตร: ~140 → 158

**ที่มา:** ผู้ใช้ตอบคำถามจาก CL-036 ว่า "Change to 158"

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/01-course-overview.md` บรรทัด 30 หัวข้อ §3 | `(5 Levels · 22 Modules + ภาคเสริม M01b · ~140 ชั่วโมง ไม่รวมภาคเสริม)` | `(5 Levels · 22 Modules + ภาคเสริม M01b · 158 ชั่วโมง ไม่รวมภาคเสริม · 170 ชั่วโมงเมื่อรวม Skills Assessment)` | ชั่วโมงของโมดูลหลักในตารางเดียวกันรวมได้ 158 (SA 4 ครั้งอีก 12 = 170) — ตรงกับข้อเสนอ AC-14 ใน audit report | ตรวจภายใน (audit AC-14) |
| 2 | `docs/assessments/README.md` บรรทัด 3 ลิงก์ไป §3 | `#3-...--140-ชั่วโมง-ไม่รวมภาคเสริม` | `#3-...--158-ชั่วโมง-ไม่รวมภาคเสริม--170-ชั่วโมงเมื่อรวม-skills-assessment` | หัวข้อเปลี่ยน anchor จึงเปลี่ยนตาม | — |
| 3 | `4. script folder/build_course_site.py` comment ที่ผลรวมชั่วโมง | NOTE ว่าไม่ตรงกับ ~140 | บอกว่าตรงกับหัวข้อ §3 แล้ว | comment ล้าสมัย | — |
| 4 | `1. memory folder/fact-check-verdicts.csv` | — | + rule `internal` สำหรับบรรทัด 3 ของ `assessments/README.md` (ลิงก์ภายใน) | ข้อความเปลี่ยนจึงกลับเข้าคิว todo | — |
| 5 | `docs/site/index.html` + artifact https://claude.ai/artifact/2ANrjupUNJMJ42m2dDvjUE (version 1797793447-4bb1, ส่วนตัว) | — | สร้างใหม่ | ให้หน้า "รายละเอียดหลักสูตร" แสดง 158 | — |

**ผลตรวจ:** `run_all.py` ผ่าน 9/9 (ตัวตรวจลิงก์ของเว็บ 0 ปัญหา) · fact-check todo 53 เท่าเดิม · หน้าแรกของเว็บแสดง 158 ชั่วโมง
**ยังไม่ได้ทำ (ส่วนที่เหลือของ AC-14):** §7 "แผนการเรียน 12 สัปดาห์ (part-time ~12 ชม./สัปดาห์)" = 144 ชม. ยังไม่พอสำหรับ 170 ชม. — ไม่ได้แก้ เพราะต้องจัดโมดูลลงสัปดาห์ใหม่ · `exam_bank.py` ยังกันหัวข้อ "AC-14 course hours" ไว้ เพราะ AC-14 ยังไม่ครบ

---

## 2026-12-21 — CL-036 · เว็บสื่อการสอนของทั้งหลักสูตร (หน้าภาพรวม + ทุกโมดูล + แบบฝึก + ข้อสอบ)

**ที่มา:** ผู้ใช้ "นายสร้างเว็บหน้าภาพรวม ที่สามารถลิงก์ไปเนื้อหาเรียน ข้อสอบ แบบฝึกที่ทำหน่อย อย่าง docs\\modules ให้สร้างเป็นหน้าเว็บที่เป็นสื่อการสอนให้เข้าใจง่าย แล้วสามารถลิงก์ไปแบบฝึกหัดได้"
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):**
1. ทำเป็น **หน้าเว็บเดียว** (hash routing ต่อหน้า) แทนหลายไฟล์ เพราะลิงก์ภายใน artifact ที่ใช้ `#id` ทดสอบแล้วว่าใช้ได้ (CL-033) และลิงก์ข้ามไฟล์ใน artifact ยังไม่เคยทดสอบ
2. ข้อมูลหน้าแรกดึงจาก `docs/01-course-overview.md` ด้วย script ไม่เขียนเอง: ตาราง §3 → แผนที่เส้นทาง 5 level, ตาราง §1 → ปุ่ม "พื้นฐานของคุณ" ที่ไฮไลต์โมดูลแนะนำ (แสดงข้อความในตารางเดิมคู่กัน), §4 → 7 ส่วนของโมดูล, §5 → น้ำหนักคะแนน; Final Exam จาก M22 §3; SA จาก `assessments/README.md`
3. **ไม่ใส่เนื้อหาผู้สอน** (`docs/instructor/` — เฉลย, คลังข้อสอบ Final, bug catalogue), `docs/audit/`, แผนโปรเจกต์ และ master curriculum (ร่างรออนุมัติ) — เว็บนี้สำหรับผู้เรียน ลิงก์ไปไฟล์เหล่านี้และโค้ดใน `tests/` แสดงเป็น path แทนลิงก์เสีย
4. หน้าโมดูลมีปุ่มลัด (วัตถุประสงค์ · Lab · แบบทดสอบ · checklist) และกล่อง "แบบฝึกของบทนี้" = Lab ในบท + แบบฝึกเพิ่ม (map จาก `docs/exercises/README.md`: M09/M10/M17 → Playwright, M11/M12 → Workbook/Assignments, M15 → Very Hard Way) + Skills Assessment ที่สอบเมื่อจบ level
5. checklist `- [ ]` ในโมดูลติ๊กได้จริง และติ๊ก "เรียนบทนี้จบแล้ว" ได้ (เก็บใน localStorage ของเบราว์เซอร์เท่านั้น)
6. เขียนตัวแปลง Markdown ใหม่ (`mdsite.py`) แทนการขยาย `build_vhw_site.py` เพราะโมดูลใช้รูปแบบที่ตัวเดิมไม่รองรับ (list ซ้อน 107 จุด, task list 131 จุด, บรรทัดต่อของ list 52 จุด, `<details><summary>` บรรทัดเดียว) — `build_vhw_site.py` คงไว้เหมือนเดิมเพื่อไม่ให้หน้า VHW ที่ใช้อยู่เปลี่ยน

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `4. script folder/mdsite.py` (ใหม่) | — | ตัวแปลง Markdown → HTML: heading id แบบ GitHub, list ซ้อน, task list, fence ใน list, details บรรทัดเดียว, tag inline ที่อนุญาต (`b`, `code`, ...) และ entity | รองรับเนื้อหาทั้งคอร์ส | — |
| 2 | `4. script folder/build_course_site.py` (ใหม่) | — | สร้าง `docs/site/index.html` 58 หน้า + ตรวจลิงก์หน้า/หัวข้อ, markdown ค้าง, tag ซ้อนผิด (exit 1 ถ้ามีปัญหา) | workflow ข้อ 2–3 | — |
| 3 | `4. script folder/templates/course_site.html` (ใหม่) | — | หน้าแรก (แผนที่ 5 level + ปุ่มเลือกพื้นฐาน + 7 ส่วนของโมดูล + อ่าน/ทำ/ตรวจ + การ์ดแบบฝึก/ข้อสอบ/ตัวช่วย), หน้าข้อสอบ, เมนูด้านข้าง (มือถือเป็นปุ่ม "เมนู") | สื่อการสอนที่เข้าใจง่าย | — |
| 4 | `4. script folder/run_all.py` | — | + ขั้น "Course website (build + link check)" | สร้างและตรวจทุกครั้งที่รันชุดตรวจ | — |
| 5 | `4. script folder/README.md` | — | + แถว `build_course_site.py` + `mdsite.py` | เอกสาร script | — |
| 6 | `docs/assessments/README.md` บรรทัด 3 ลิงก์ไป §3 ของ overview | `#3-โครงสร้างหลักสูตร-5-levels--22-modules--140-ชั่วโมง` | `#3-โครงสร้างหลักสูตร-5-levels--22-modules--ภาคเสริม-m01b--140-ชั่วโมง-ไม่รวมภาคเสริม` | anchor เดิมไม่ตรงกับหัวข้อปัจจุบัน (ลิงก์เสียบน GitHub ด้วย) — ตัวตรวจของเว็บเจอ | — |
| 7 | `docs/modules/M12-robot-framework-advanced.md` บรรทัด 172 ลิงก์ไป workbook ระดับ 8 | `...--8-ชม` | `...--95-ชม` | หัวข้อ workbook เปลี่ยนเป็น "⏱ 9.5 ชม." แล้ว anchor เก่าจึงเสีย | — |
| 8 | `docs/site/index.html` (สร้างจาก script) + artifact ใหม่ https://claude.ai/artifact/2ANrjupUNJMJ42m2dDvjUE (ส่วนตัว) | — | 1,074 KB | ไฟล์ที่เปิดดูได้ทันที | — |

**พบระหว่างทำ (ไม่ได้แก้ — รอผู้ใช้ตัดสิน):** หัวข้อ §3 ของ `01-course-overview.md` เขียน "~140 ชั่วโมง ไม่รวมภาคเสริม" แต่ชั่วโมงในตารางโมดูลหลักรวมได้ **158** (ไม่รวม SA 12 ชม. และภาคเสริม) — หน้าเว็บจึงแสดง 158 พร้อมบอกว่า "รวมตามตารางโมดูล" ไม่ได้ใช้ตัวเลข ~140
**ผลตรวจ:** ตัวตรวจในตัว builder 0 ปัญหา (ลิงก์หน้า, 202 ลิงก์หัวข้อ, markdown ค้าง, tag ซ้อน) · จำนวน Lab 79 และคำถาม quiz 111 ตรงกับ `audit_structure.py` · `run_all.py` ผ่าน 9/9 · fact-check todo 53 เท่าเดิม · เปิดใน browser pane: หน้าแรก, ปุ่ม Developer → SDET ไฮไลต์ 20 โมดูล (M06, M08 จาง), หน้า M09 + ปุ่มไปแบบทดสอบ, หน้าข้อสอบ, Workbook (list ซ้อน + คำใบ้) — ไม่มี scroll แนวนอนที่ 790px
**ยังไม่ได้ทำ:** ไม่ได้ลองบนมือถือจริงและ dark mode · ไม่ได้ลองกับผู้เรียน · ยังไม่ commit

---

## 2026-12-21 — CL-035 · กล่อง "เรื่องเดียวกันใน Playwright และ Robot" ท้ายบท 02–10 ของ Very Hard Way

**ที่มา:** ผู้ใช้ "ฉันอ่านแล้วรู้สึกยังไม่เข้าใจ Test Automation สำหรับ robot หรือ playwight" → Claude อธิบายด้วย test case เดียวกันใน 3 แบบ แล้วเสนอเพิ่มกล่อง → ผู้ใช้ "Add the boxes"
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):** (1) วาง section ใหม่ `## เรื่องเดียวกันใน Playwright และ Robot` ก่อน `## สรุป` ทุกบท 02–10 (บท 11 มีตารางเทียบอยู่แล้ว) · (2) รูปแบบเดียวกันทุกบท: ตาราง "ที่เราสร้าง → Playwright → Robot" + โค้ดจริงจาก `tests/playwright` และ `tests/robot` ของโปรเจกต์ (ระบุ path) + "ความต่างที่ควรรู้" · (3) ใช้เฉพาะโค้ดที่มีอยู่จริง — script ตรวจแล้วทุกบรรทัดในตัวอย่างมีอยู่ในไฟล์ของโปรเจกต์ (0 mismatch) · (4) ข้อเท็จจริงที่เอกสารไม่ระบุ วัดจริงแทนแล้วเขียนว่า "เราวัดจริง" พร้อมรุ่น · (5) ตัดข้อความที่ยืนยันไม่ได้ออกก่อนใส่: กลไกที่ Playwright คุยกับ browser (เอกสาร intro/browsers ไม่ได้บอก), fixture ระดับ worker, ข้ออ้างว่า runner จริงไม่เจอปัญหา `-m` import ซ้ำ, การอ้างถึง capstone ที่ไม่มีจริง

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `02-assertions.md` | — | `expect_equal` ↔ `expect(...).toHaveText` ↔ `Get Text ==`; exit code (Playwright 1 / Robot = จำนวนที่ล้ม) | เชื่อมสิ่งที่สร้างกับเครื่องมือจริง | REF-021, REF-022, REF-094, REF-168 |
| 2 | `03-runner.md` | — | discovery (testMatch ค่าตั้งต้น), `-k` ↔ `--grep` ↔ `--test/--include`, ไม่มี test: exit 5 ↔ 1 ↔ 252 | 〃 | REF-021, REF-163, REF-168 |
| 3 | `04-fixtures.md` | — | `yield` ↔ `await use()` ↔ Setup/Teardown; ฉีดตามชื่อ; `newApi` factory ↔ `cod_order` | 〃 | REF-021, REF-162 |
| 4 | `05-http-client.md` | — | APIRequestContext ไม่โยน (เหมือนเรา) vs RequestsLibrary ล้มเมื่อ 4xx/5xx (เหมือน urllib) + `expected_status`; หนึ่ง user = หนึ่ง client | 〃 | REF-164, REF-169 |
| 5 | `06-database.md` | — | DatabaseLibrary (`Connect To Database`, `Check Row Count`); ชุด Playwright ไม่มี DB test; Robot ไม่ได้เปิดแบบ read-only | 〃 | REF-170 |
| 6 | `07-webdriver.md` | — | chromedriver ของเรา vs Playwright เปิด browser เอง; Browser library = Playwright ข้างใน; context ต่อ test | 〃 | REF-022, REF-100, REF-143 |
| 7 | `08-waiting.md` | — | `wait_until` ↔ assertion ที่ลองซ้ำ; actionability 5 ข้อของ Playwright vs 2 ข้อของเรา; ตัวอย่าง Log Out / Lab card | 〃 | REF-022, REF-070, REF-094 |
| 8 | `09-page-objects.md` | — | `LoginPage.ts` ↔ `login_page.resource`; Robot resource มี keyword ตรวจผล (ต่างจากกฎของบทนี้) | 〃 | REF-021, REF-167 |
| 9 | `10-reporting.md` | — | `--junit` ↔ reporter `junit` ↔ `--xunit`; screenshot ↔ `only-on-failure` ↔ `run_on_failure` | 〃 | REF-021, REF-022, REF-165, REF-166 |
| 10 | `05-http-client.md` (หลังเขียน) | อ้างคอมเมนต์ใน `test.ts` เป็นภาษาอังกฤษในเครื่องหมายคำพูด | เล่าความหมายเป็นภาษาไทยแทน | ข้อความที่ยกมาไม่ตรงตัวอักษร (ต้นฉบับมี `"users"` ในเครื่องหมายคำพูด) | — |
| 11 | `2. reference folder/references.md` | ถึง REF-161 | + REF-162–170 (Playwright fixtures, testMatch, APIRequestContext, reporters, use options, POM, CLI; RequestsLibrary 0.9.7 และ DatabaseLibrary 2.5.0 จาก source ที่ติดตั้ง) · ขยาย REF-021, REF-022, REF-094 · REF-070/100/143 เพิ่ม "Used in" | ทุกข้อความใหม่อ้างได้ | REF-162–170 |
| 12 | `4. script folder/audit_structure.py` `--vhw` | — | บท 02–10 ต้องมี section นี้ และต้องอยู่ก่อน `## สรุป` | กันหายเมื่อแก้บทภายหลัง | — |
| 13 | `4. script folder/build_vhw_site.py` | `\|` ในตารางแสดงเป็น `\|` | แสดงเป็น `\|` → `|` | ตาราง glob ของ Playwright ในบท 03 | — |
| 14 | `1. memory folder/fact-check-verdicts.csv` | — | + กฎ CL-035 6 ข้อ | queue: very-hard-way todo 0 | REF-021, REF-022, REF-070, REF-143, REF-167, REF-168 |
| 15 | `docs/very-hard-way/site/index.html` + artifact version 3 (ยังเป็นส่วนตัว) | — | build ใหม่ | — | — |

**วัดจริงในเครื่องนี้:** Robot Framework 7.5.1: 2 test ล้ม → rc 2, `--test` ไม่ตรง → rc 252 · Playwright 1.65.0: `--grep` ไม่ตรง → "No tests found" exit 1, เปิด BUG_MODE แล้ว test BUG-13 ล้ม 2 ตัว → exit 1 (หลังวัดแล้ว `POST /api/test/reset` คืน bugMode=false)
**เอกสารที่เปิดไม่ได้:** หน้า docs ของ RequestsLibrary, Browser library, DatabaseLibrary แสดงแค่ JS shell → อ่าน docstring/source ที่ติดตั้งใน `.venv` แทน
**ผลตรวจ:** `run_all.py` ผ่าน 8/8 · `audit_structure.py --vhw` 0 ปัญหา · text lint 0 · queue todo 53 (เท่าเดิม ทั้งหมดเป็นงานเก่า) · REF ที่อ้างมีครบ ไม่มี ID ซ้ำ · หน้าเว็บไม่มี markdown ค้าง ดูบท 05 ใน browser pane แล้ว
**ยังไม่ได้ทำ:** ยังไม่ได้ให้ผู้เรียนจริงลองอ่าน · ยังไม่ commit

---

## 2026-12-21 — CL-034 · หัวกล่อง check บนหน้าเว็บ Very Hard Way เป็นภาษาไทย + วงกลมนิ่ง

**ที่มา:** ผู้ใช้ถามว่า "Waiting for the check คืออะไร" แล้วสั่งให้ "เปลี่ยนหัวกล่องเป็นภาษาไทยที่บอกตรง ๆ เช่น "Check ที่ต้องผ่าน (รันเองด้วยคำสั่งด้านล่าง)" แล้วเปลี่ยนวงกลมหมุนเป็นวงกลมว่างที่อยู่นิ่ง ๆ"

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `4. script folder/build_vhw_site.py` ฟังก์ชัน `quote()` หัวกล่อง check | `Waiting for the check` | `Check ที่ต้องผ่าน (รันเองด้วยคำสั่งด้านล่าง)` | หน้าเว็บไม่ได้ตรวจอะไรเอง ผู้เรียนต้องรัน `vhw_check.py` เอง คำเดิมทำให้เข้าใจว่าหน้าเว็บกำลังรอผล | REF-142 (ที่มาของคำเดิม) |
| 2 | `4. script folder/templates/vhw_site.html` `.check li::before` | วงกลมเปิดหนึ่งด้าน หมุนด้วย `@keyframes spin` (+ กฎ reduced-motion) | วงกลมว่างสีแดงอยู่นิ่ง ลบ `@keyframes spin` และกฎ reduced-motion ที่ไม่จำเป็นแล้ว | ภาพหมุนสื่อว่ามีอะไรทำงานอยู่ ซึ่งไม่จริง | — |
| 3 | `docs/very-hard-way/site/index.html` + claude.ai artifact (version 2, ยังเป็นส่วนตัว) | — | build ใหม่จาก script | ให้หน้าเว็บตรงกับ script | — |

**ผลตรวจ:** หน้าเว็บมีหัวใหม่ 30 กล่อง ไม่เหลือ "Waiting for the check" · เปิดบท 03 ใน browser pane: หัวกล่องเป็นข้อความใหม่, `animation-name` ของวงกลม = `none`
**ยังไม่ได้ทำ:** ไฟล์ .md ไม่ได้แก้ (หัวกล่องอยู่ใน script เท่านั้น) · ยังไม่ commit

---

## 2026-12-20 — CL-033 · หน้าเว็บของคอร์ส Very Hard Way (build script + artifact)

**ที่มา:** ผู้ใช้ "ขอดูหน้าเว็บหน่อย" (ต่อจาก CL-032)
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):** (1) สร้างหน้าเว็บจากไฟล์ .md ด้วย script แทนการเขียน HTML ด้วยมือ เพื่อให้ .md ยังเป็นต้นฉบับเดียว แก้บทแล้ว build ใหม่ได้ · (2) วางแบบ iximiuz: เมนูบทด้านซ้ายจัดตามโมดูล, ✅ Check แสดงเป็นกล่อง "Waiting for the check" พร้อมคำสั่ง `vhw_check.py NN`, ปุ่มบทก่อน/ถัดไป, ติ๊ก "ทำบทนี้เสร็จ" (เก็บใน localStorage ของเบราว์เซอร์เท่านั้น) · (3) หน้าแรกใช้ภาพชั้นของเฟรมเวิร์ก (Engine → Drivers → Framework บน ShopLab) แทนตารางสารบัญของ README เพราะข้อมูลเดียวกัน · (4) ลิงก์ไปไฟล์นอกคอร์ส (`../modules/...`) แสดงเป็นข้อความพร้อม path ใน tooltip แทนลิงก์ที่กดไม่ได้

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `4. script folder/build_vhw_site.py` (ใหม่) | — | แปลง Markdown ที่บทเรียนใช้ (heading, code, list, table, quote, details, inline) → HTML หน้าเดียว | workflow ข้อ 2: ใช้ script ไม่ทำมือ | — |
| 2 | `4. script folder/templates/vhw_site.html` (ใหม่) | — | template หน้าเว็บ (ขาว-ดำ-แดง, Archivo + IBM Plex Sans Thai, dark mode, รองรับจอ 360px) | แยกหน้าตาออกจาก logic | — |
| 3 | `docs/very-hard-way/site/index.html` (สร้างจาก script) | — | 12 บท, 30 กล่อง check รวม 43 ชื่อ, 235 KB | ไฟล์ที่เปิดดูได้ทันที | — |
| 4 | `4. script folder/README.md` | — | + แถว `build_vhw_site.py` | เอกสาร script | — |
| 5 | claude.ai artifact (ส่วนตัวของผู้ใช้) | — | https://claude.ai/artifact/Uyd5aEfN7ofe51oMW8k1YY | เปิดดูได้จากทุกเครื่อง ยังไม่ได้แชร์ให้ใคร | — |

**ผลตรวจ:** HTML parse แท็กเปิด-ปิดครบ 0 error · ไม่เหลือ markdown ดิบ (`**`, `](`, `>`, ```` ``` ````) นอก code · จำนวนชื่อ check ในหน้า = 43 ตรงกับ `vhw_check.py` · เปิดใน browser pane: หน้าแรก, บท 03 (กล่อง warn, check, code + Copy), สลับบทผ่านเมนูทำงาน · ไม่มี scroll แนวนอนที่ 790px
**ยังไม่ได้ทำ:** ไม่ได้ลองบนมือถือจริงและ dark mode ด้วยตา · ไม่มีเนื้อหาใหม่ ไม่มีข้อเท็จจริงใหม่ให้ fact-check (ข้อความทั้งหมดมาจาก .md ของ CL-032) · ยังไม่ commit

---

## 2026-12-20 — CL-032 · คอร์สใหม่ "Test Automation the (Very) Hard Way" (12 บท + checker 43 ข้อ + reference solution)

**ที่มา:** ผู้ใช้ "อยากให้นายไปศึกษา https://labs.iximiuz.com/courses/kubernetes-the-very-hard-way-0cbfd997 เพื่อที่ทำเป็นจัดทำเนื้อหา แบบตัวอย่างเว็บนี้ สำหรับการเรียน automate test"
**ศึกษาต้นแบบ (REF-142):** อ่านด้วย browser จริง (หน้า landing, Tips, บท containerd) — โครงสร้าง Introduction → Worker Node → Control Plane → Cluster · แต่ละบทมี Overview/objectives → ขั้นตอน → ระบบตรวจอัตโนมัติ "Waiting for…" → คำสั่งที่ตั้งใจให้ fail (⚠️) เพื่อชี้ไปขั้นถัดไป → Hint → Summary → Related → References → prev/next
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):**
1. แปลงแนวคิด "สร้างจากชิ้นล่างสุดเองโดยไม่ใช้ tool สำเร็จรูป" มาเป็น **สร้าง framework ชื่อ `hardway` ด้วย Python stdlib ล้วน** (ไม่มี pytest/Playwright/Selenium) — เพราะคอร์สหลักสอน tool สำเร็จรูปอยู่แล้ว คอร์สนี้ตอบว่า "tool เหล่านั้นทำอะไรข้างใน"
2. ลำดับบทไล่จากล่างขึ้นบน: assertions → runner → fixtures → HTTP (urllib) → DB (sqlite3 read-only) → raw W3C WebDriver → waiting → page objects → reporting (JUnit XML + screenshot) → conclusion
3. ทดแทน "Waiting for…" ของต้นแบบด้วย `tools/vhw_check.py` (43 checks, บท 02–11) ที่รันโค้ดของผู้เรียนจริงใน subprocess แล้วแสดง `[ OK ]`/`[WAIT]` พร้อมเหตุผล
4. ทุก "⚠️ fail ที่ตั้งใจ" ใช้ output ที่จับจากการรันจริง และหลายข้อมาจากปัญหาที่เจอจริงตอนเขียน (account lock, stock หมด, double import) — เป็นเรื่องจริงไม่ใช่แต่งขึ้น
5. ทดสอบกับ ShopLab (ไม่ใช่ LoanLab) เพราะมี Bug Mode + `/api/test/reset` + `/api/test/users` ครบ ทำให้ checker ยืนยันได้ว่า suite ของผู้เรียน **จับบั๊กได้จริง** (BUG-03, BUG-10, BUG-12, BUG-13)
6. วางเป็น supplement P2 หลัง M15 (ไม่บังคับ) เพราะต้องเขียน Python ได้ระดับกลาง

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/very-hard-way/` (ใหม่ 13 ไฟล์) | — | README + 00-welcome, 01-tips, 02–10 บทสร้าง framework, 11-conclusion (ตารางเทียบกับ tool จริง + capstone E1–E6) · ทุกบท 02–11: วัตถุประสงค์ → ขั้นที่ N + ✅ Check → ⚠️ → `<details>` hint → สรุป → ทบทวน 3 ข้อ → เกี่ยวข้อง → อ้างอิง → nav | รูปแบบตามต้นแบบ แต่ใช้ภาษาไทย + English technical terms ตาม convention | REF-142–161 |
| 2 | `tests/very-hard-way/solution/` (ใหม่) | — | `hardway/` 9 module (asserts, runner, fixtures, report, api, db, wait, webdriver) + `tests/` 14 tests + page objects 3 ตัว + `first_check.py` | reference solution ที่ checker ใช้ยืนยันว่าบทเรียนทำได้จริง | REF-143–161 |
| 3 | `tools/vhw_check.py` (ใหม่) | — | checker 43 ข้อ: `list`/`all`/`NN`, `--workspace/--base-url/--driver-url/--db` · Bug Mode check แล้ว `POST /api/test/reset` เสมอ | ทดแทน "Waiting for…" · reset เพราะ BUG-12 ไม่คืน stock | โค้ด `practice-app/` |
| 4 | `docs/instructor/very-hard-way-keys.md` (ใหม่) | — | สถานะ solution ระหว่างทาง, ปัญหาที่ผู้เรียนเจอบ่อย, เกณฑ์ capstone, ข้อจำกัด | ผู้สอนตรวจงานได้ | — |
| 5 | `docs/01-course-overview.md` ตารางโมดูล | ไม่มี | แถวหลัง M15: "Very Hard Way … \| 14 \| P2" | ผู้เรียนหาคอร์สเจอจากหน้าหลัก | — |
| 6 | `2. reference folder/references.md` | ถึง REF-141 | + REF-142–161 (iximiuz, W3C WebDriver2 WD, Python docs ×9, pytest ×5, Fowler PageObject, Selenium Manager, Chrome for Testing, junitxml) | ทุกข้อความเชิงเทคนิคในบทอ้างได้ · เดิมตั้งเลข 136–155 ชนกับ CL-030 จึงเลื่อน +6 ทุกที่ | REF-142–161 |
| 7 | `4. script folder/audit_structure.py` | ตรวจเฉพาะโมดูล M | + `--vhw`: ตรวจรูปแบบบท, จำนวนคำถาม = คำตอบ, ชื่อ ✅ Check ตรงกับ `LESSONS` ใน checker ตามลำดับ | ปรับ script เดิมแทนสร้างใหม่ (ตาม workflow ข้อ 2) | — |
| 8 | `4. script folder/run_all.py`, `README.md` | — | + ขั้น "Structure audit (Very Hard Way lessons vs checker)" + เอกสาร `--vhw` | รวมใน pipeline ตรวจปกติ | — |
| 9 | `1. memory folder/fact-check-verdicts.csv` | — | + กฎ CL-032 (verified/internal/skip) ของไฟล์ very-hard-way · กฎ cross-reference "Robot Workbook 3." แยกรายไฟล์ (`07-webdriver.md`, `08-waiting.md`, `09-page-objects.md`) เพราะ suffix `very-hard-way/` ไม่ match ท้าย path | queue ส่วน very-hard-way todo 0 (verified 10, internal 10, skip 15) | REF-142–161 |
| 10 | `3. asset folder/lint-allowlist.txt` | — | + `ในที่ที่`, `ถ้าย้าย` | DUP-TH false positive 2 จุด | — |
| 11 | `.gitignore` | — | + `vhw-workspace/`, `tests/very-hard-way/solution/artifacts/`, `tests/very-hard-way/solution/*.xml` | ไม่ commit งานผู้เรียนและ output ที่สร้างตอนรัน | — |

**ข้อความที่ตัด/แก้เพราะยืนยันไม่ได้:** CDP ในแผนผัง (ตัด), "~50 ms" (ตัด), aside เรื่อง pytest entry point ในบท 10 (ตัด), ข้อความ pytest failed vs error (แก้เป็นถ้อยคำตามตัวอย่างใน doc อ้าง REF-156, REF-157) · หนังสือ Kent Beck เปิดไม่ได้ (403) จึงไม่อ้าง

**ปัญหาที่เจอระหว่างทำและแก้แล้ว (กลายเป็นเนื้อหาสอน):**
- `wait_for_url(base_url+"/")` match `/login` ด้วย → test จบเร็วเกิน → ใช้ `"/login" not in url` (บท 08)
- รอบที่ 3 ขึ้นไป "Account is locked" เพราะใส่รหัสผิดกับ `jane` ที่ใช้ร่วมกัน (REQ-AUTH-05) → ใช้ `customer` ที่สร้างใหม่ทุก test → เขียว 6 รอบติด (บท 05)
- stock ลด 50 → 36 → 33 → 27 ทุกรอบ → factory fixture `cod_order` ยกเลิก order ตอน teardown → คงที่ 50 สามรอบ (บท 06)
- screenshot ไม่ถูกบันทึกเพราะ `python -m` import runner สองครั้ง (`__main__` กับ `hardway.runner`) → แก้ที่ `__main__` (⚠️ ของบท 10)
- WebDriverError prefix ซ้ำ "no such element: no such element" → แก้ใน solution และข้อความบท 07
- Chrome 159 แต่ chromedriver cache 158 → selenium-manager ดึง 159.0.8154.112

**ผลตรวจ:**
- `vhw_check all` กับ solution: 10/10 บท ทุก check OK (2 รอบ, รอบหลังหลังแก้ทั้งหมด)
- workspace ที่สร้างจาก **ข้อความในบทเรียนเท่านั้น** ทีละบท (02→10): ทุกบท OK · ws10 รวม 10/10
- เปิด Bug Mode: suite fail 5 (BUG-10, BUG-13 ×2, BUG-12, BUG-03), error 0
- `audit_structure.py --vhw`: ผ่าน · text lint 0 · queue very-hard-way todo 0

**ยังไม่ได้ทำ / ข้อจำกัด:** ยังไม่ pilot กับผู้เรียน · ยังไม่ลองบน Linux/macOS (ทดสอบบน Windows 11 เท่านั้น) · ตัวอย่าง GitLab CI ในบท 10 ไม่ได้รันจริง · W3C WebDriver2 เป็น Working Draft (26 Nov 2026) อาจเปลี่ยน · ยังไม่ commit

---

## 2026-12-20 — CL-031 · เพิ่มแผนผัง system design 6 รูปลงบทเรียน (M13, M14, M15, M16 ×2, M18, ภาพรวมคอร์ส)

**ที่มา:** ผู้ใช้ "ในเนื้อหาบทเรียนอยากให้เพิ่ม แผนผัง system design"
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):** (1) ตีความ "system design" = แผนผังสถาปัตยกรรมของระบบที่คอร์สใช้ (ShopLab/LoanLab, ชุด test, environment, CI) ไม่ใช่เรื่อง system design interview · (2) ใช้ **ASCII ใน code block** เหมือนแผนผังเดิมของ M01b/M05/M15 เพราะแสดงผลได้ทุกที่ ไม่ต้องพึ่ง renderer และ diff ได้ · (3) **ไม่เพิ่มใน M01b §12.1 และ M12 §1** เพราะมีแผนผังสถาปัตยกรรมและ keyword layer อยู่แล้ว · (4) ทุกเส้น/ชื่อในแผนผังตรวจจากโค้ดและ workflow จริง ไม่ใช่เขียนจากความจำ

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/01-course-overview.md` §9 | รายการวิธีใช้ ShopLab ไม่มีภาพรวม | แผนผังชุด test (Playwright/Robot/Newman/k6) → ShopLab (หน้าเว็บ, /api, SQLite) และ CI | ผู้เรียนเห็นภาพรวมก่อนเข้าโมดูล | โค้ด `practice-app/`, `tests/` |
| 2 | M13 §1 | ข้อความอย่างเดียว | แผนผัง UI test กับ API test เข้าระบบทางไหน + ลำดับ middleware (chaos → authenticate → test hooks → routes → 404) และโยงเข้า checklist หัวข้อ 2 | อธิบายว่าทำไม API test เห็นบั๊กที่ UI ซ่อน (BUG-10, BUG-08) | `server.js`, `middleware.js` |
| 3 | M14 §2 | รายการตารางแบบ text | แผนผัง ER ของ ShopLab และ LoanLab พร้อม CASCADE และตารางที่ไม่มี FK | วางลำดับสร้าง/ลบ test data ได้ | `db.js`, `loanlab/schema.js` |
| 4 | M15 §2 | มีแต่แผนผังชั้น (static) | แผนผัง runtime: global.setup → fixture → page/API object → ShopLab | เห็นว่ากฎเหล็กข้อ 2–3 ทำงานตอนรันอย่างไร | `global.setup.ts`, `fixtures/test.ts`, `src/pages/*` |
| 5 | M16 §5 | ตาราง environment | แผนผัง environment: local 2 instance vs CI หนึ่ง ShopLab ต่อ job + ข้อควรระวัง worker ใช้ DB เดียวกัน | ผูกกับ lab isolation | `test.yml`, `playwright.config.ts`, `db.js` (`SHOPLAB_DATA_DIR`) |
| 6 | M16 §7 | รายการเครื่องมือ mock | แผนผังสลับ dependency จริงเป็น stub (ระบุว่าเป็นรูปแบบในงานจริง ShopLab ไม่มี payment gateway) | กันเข้าใจผิดว่า ShopLab ฝึก integration จริง | M01b §12.1 |
| 7 | M18 §1 | แผนผัง trigger แบบบรรทัดเดียว | job graph ของ `test.yml` (`needs: unit`, shard 1/2, pabot 4, newman) + อะไร upload artifact | ตรวจแล้ว: api-newman ไม่ upload artifact | `.github/workflows/test.yml` |

**ข้อผิดพลาดที่แก้ระหว่างทำ:** ร่างแรกของ M15 ใช้ชื่อ `ProductPage`/`CheckoutPage.pay()` และ M18 บอกว่าทุก job upload artifact — ตรวจกับโค้ดแล้วแก้เป็น `CatalogPage.addToCart`, `CheckoutPage.payByCard`, และระบุว่า api-newman ไม่ upload · ร่างแรกของ M16 บอกว่า instance สองใช้ DB แยกอัตโนมัติ — ที่จริงต้องใช้ Docker คนละ container หรือ `SHOPLAB_DATA_DIR`
**การตรวจ:** `run_all.py` ผ่านทุกรายการ (links 0 broken, text lint 0, exam bank 90 ข้อ) · queue `todo` 53 เท่าเดิม (เพิ่ม verdict 1 กฎสำหรับย่อหน้า stub ของ M16)
**ยังไม่ได้ทำ:** ไม่ได้ render ดูใน viewer/GitHub (กรอบขวาของ diagram ที่มีภาษาไทยอาจเหลื่อมเล็กน้อยตามฟอนต์) · ไม่ได้ commit

---

## 2026-12-13 — CL-030 · เพิ่มเนื้อหาจากคู่มือ Robot 2 เล่มครบทั้งชุด A และ B (Workbook 3.7, 3.8, 5.5, 5.6, 8.8 + M07, M12, M18, cheat sheet, เส้นทาง 90 วัน)

**ที่มา:** ผู้ใช้ "Start with XPath (A1+B1) แล้วอยากเพิ่มเนื้อหาที่ยังขาดอยู่ให้ครบถ้วน" — ทำตามข้อเสนอใน `docs/audit/2026-12-13-robot-docs-import-assessment.md` (CL-029) ทุกข้อ
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):** (1) กับดักไวยากรณ์เป็น **5.5** และกับดักหน้างานเป็น **5.6** แทน 1.5/5.5 ตามที่เสนอ — ทั้งคู่ต้องเปิด browser และต้องใช้วิธีคิดแบบ debug จึงเข้ากับระดับ 5 มากกว่าระดับ 1 (2) ทุกตัวอย่างเขียนใหม่บน ShopLab/LoanLab โดยเพิ่มการ์ด 16–17 ใน `/lab` แทนการยกหน้าจอของต้นฉบับ (3) ข้อของ field manual ที่ทดลองซ้ำบน RF 7.5.1 แล้ว **ไม่เกิด** ไม่นำมาสอนเป็นกับดัก

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `practice-app/public/lab.html`, `js/lab-traps.js` (ใหม่), `css/style.css` | `/lab` 15 การ์ด | การ์ด 16 "Locator lab" (label ไม่ผูก input, id/`data-v-*` เปลี่ยนทุก re-render, เมนูซ้อน, แท็บที่ข้อความครึ่งหนึ่งอยู่ใน `<span>`, ตารางเลขบัญชีขึ้นต้นเหมือนกัน, หัวคอลัมน์ Status/Status changed, dialog ที่มีช่องซ้ำ) · การ์ด 17 "Field traps" (ฟอร์มไม่ล้างค่า, mask โผล่หลังคลิก 80 ms, dialog error E-NODATA/E-SESSION, เมนูข้างที่เลื่อนได้) | ให้กับดักของ field manual เกิดซ้ำได้บนระบบฝึก ไม่ใช้หน้าจอธนาคาร | INP-003 |
| 2 | Workbook **3.7** + `exercises/L3_xpath/`, `solutions/workbook/L3_xpath/` | – | 8 locator ที่ผิดคนละแบบ (เจอ 0 / หลายตัว / ผิดตัว) · starter พัง 8/8 · เฉลยผ่าน 8/8 สามรอบ | A1 | REF-135, REF-136 |
| 3 | M07 | ไม่มีหัวข้ออ่าน XPath | "อ่าน XPath ให้ออก: 3 ส่วน และ 4 กับดัก" (ตัวเลขที่นับจากการ์ด 16) + Lab 07.4 + ข้อใน Skills checklist | B1 | REF-135, REF-136 |
| 4 | Workbook **5.5** + `exercises/L5_syntax_traps.robot`, `L5_05_syntax_traps_fixed.robot` | – | 6 กับดัก: comment `//` ใน Execute Javascript · `${var}` ใน IF · `007` · `and` ตัวเล็กใน Run Keywords · argument บังตัวแปร suite · dict ใน IF (ข้อความแนะนำของ Robot ผิด) · starter พัง 6/6 · เฉลยผ่าน 6/6 · `--dryrun` จับได้ 1/6 | A2 | INP-003, REF-021 |
| 5 | Workbook **5.6** + `exercises/L5_field_traps.robot`, `L5_06_field_traps_fixed.robot` | – | 5 กับดักซ้อนชั้น: ฟอร์มค้าง · mask มาช้า · ไม่มี allowlist ของรหัส error · dialog ไม่ถูกปิด (โดมิโน) · ตัวตรวจเข้มกว่าตัวทำ · starter พัง 5/5 · เฉลยผ่าน 5/5 สามรอบ ×2 ชุด | A3 | INP-003 |
| 6 | Workbook **3.8** + `exercises/L3_new_screen/`, `L3_layers/locators/history_locators.resource`, `pages/history_keywords.resource`, `tests/L3_04_loanlab_history.robot`, `intake/payment-history.md` | – | เพิ่มหน้า LoanLab Payment History เข้าเฟรมเวิร์กเดิม 4 ที่ ไม่แตะ `core/` · test template "1 test = 1 ชุดข้อมูล" · tag LL-RPT-01/02/04 | A4 | INP-003 |
| 7 | `docs/templates/new-screen-intake.md` (ใหม่) | – | ใบรับหน้าจอใหม่ 8 หัวข้อ (หน้าจอ · ข้อมูล · element · สัญญาณ · รูปแบบ · ความเสี่ยง · การออกแบบ test · ผลกระทบต่อเฟรมเวิร์ก) | A4 | INP-003 |
| 8 | Workbook **8.8** + `exercises/L8_report/scope.csv`, `tools/manager_report.py`, `tools/test_manager_report.py` | – | รายงานหน้าเดียว 5 ตัวชี้วัดจาก output.xml/json · 12 unit test (รวม end-to-end ที่สร้างไฟล์ผลด้วย `robot.run`) · ผลกับ nightly จริง: ผ่าน 139/139 แต่ **NOT READY** เพราะ LL-EOD-04 ไม่มี test | A5 | INP-002 (บท 30) |
| 9 | M12 §1 | มีแค่ผังชั้น | ตาราง "กำลังจะเขียน X → ไปไฟล์ Y" + กฎ "ห้ามใส่" ต่อชั้น (ชื่อชั้นตาม `L3_layers`) | B2 | INP-003 |
| 10 | Workbook 1.4 + `cheatsheets/robot-cheatsheet.md` + `resources/api/shoplab_api.resource` | `Get Product Id By Sku` ค้นและ fail ในตัวเดียว · เทียบด้วย `'${p}[sku]' == '${sku}'` | ข้อ 5 สัญญาของชื่อ · เพิ่ม `Find Product Id By Sku` (คืน `${None}`) แล้วให้ `Get` เรียก `Find` · เทียบด้วย `$p['sku'] == $sku` · cheat sheet หัวข้อ "Keyword naming contract" | B3 | INP-003 |
| 11 | M12 Real-world Notes | 2 ข้อ | + Robot กับ Playwright อยู่คนละชั้น · ตาราง 4 คำถามเลือกเครื่องมือ · ตารางแปลงแนวคิด Robot → Playwright | B4 — ข้อเท็จจริงของ Cypress/Playwright ตรวจกับเอกสารปัจจุบัน | REF-137, REF-138, REF-088, REF-070, REF-080 |
| 12 | cheat sheet | ไม่มีหัวข้อ RF 7 | "Robot Framework 7.x" (VAR, GROUP, ชนิดตัวแปร, Secret) + กับดัก 5 ข้อ + "Before upgrading" 7 ข้อ | B5 — ทดลองซ้ำทุกข้อบน 7.5.1 | REF-074, REF-141 |
| 13 | M18 | ไม่มี Real-world Notes | เพิ่ม: log.html ใน Jenkins กับ CSP (ทาง Resource Root URL vs แก้ property) · นโยบาย rerun เพื่อวิเคราะห์ (ผลรอบแรกเป็นผลหลัก, exit code 252) | B6 + โครงโมดูลที่ขาดหัวข้อ Real-world Notes | REF-139, REF-140 |
| 14 | `docs/exercises/robot/README.md` | ตารางไฟล์ | + เส้นทาง 90 วัน 3 ช่วงพร้อมเกณฑ์ที่วัดได้ ผูกกับแบบฝึก | B7 | INP-003 |
| 15 | จำนวนแบบฝึก/ชั่วโมง (workbook, 01-course-overview, exercises/README, robot/README, M11, M12, exercises/README ของ tests, solutions README) | 44 แบบฝึก ~61 ชม. · ระดับ 3 = 11 · ระดับ 5 = 6 · ระดับ 8 = 8 · `/lab` 15 แบบ | 49 แบบฝึก ~70 ชม. · ระดับ 3 = 15.5 · ระดับ 5 = 9 · ระดับ 8 = 9.5 · `/lab` 17 แบบ | นับหัวข้อ `###` ได้ 49 และผลรวมชั่วโมงรายระดับ = 70 | – |
| 16 | `docs/instructor/robot-workbook-keys.md` | ถึง 3.6, 5.4, 8.7 | + key ของ 1.4 ข้อ 5, 3.7, 3.8, 5.5, 5.6, 8.8 พร้อมตัวเลขที่วัด · ลบ path ภายในโปรเจกต์ต้นทางที่หลงเหลือในหมายเหตุของ 6.6 | ตามกฎ CLAUDE.md เรื่องตัด path ของโปรเจกต์ | – |
| 17 | `4. script folder/_common.py` | `prose_lines` ตัดเฉพาะ inline `` `code` `` | ตัด `<code>…</code>` ด้วย (คำใบ้ใน `<details>` ใช้ HTML) → text lint ไม่รายงานชื่อ keyword `Execute Javascript` ผิดว่าเป็นคำสะกดผิด | ปรับสคริปต์แทนการแก้เนื้อหาที่ถูก | – |
| 18 | `3. asset folder/lint-allowlist.txt` | – | + `ต้องรองรับ` (DUP-TH false positive "องรอง") | ภาษาไทยถูกต้อง | – |
| 19 | `1. memory folder/fact-check-verdicts.csv` | กฎ "(44 แบบฝึก" | กฎ "(49 แบบฝึก" + กฎใหม่ 31 ข้อของ CL-030 (match ที่มีจุลภาคครอบ `"`) | queue todo 104 → 53 (HEAD = 61; ที่เหลือเป็นของเดิม) | REF-074, REF-137–141 |

**ข้อของ field manual ที่ล้าสมัย/ไม่เกิดบน RF 7.5.1 (บันทึกไว้ ไม่สอนเป็นกับดัก):** `IF ${element}` กับ WebElement ผ่านได้ · `[Arguments] ${report}=${REPORT}` ได้ค่าของตัวแปร suite ถูกต้อง ("weekly") · ตารางเทียบเครื่องมือที่ว่า Cypress รองรับ Electron — เอกสาร Cypress ปัจจุบันบอกว่า "Electron is deprecated as a test browser" (REF-137)

**สิ่งที่ค้นพบระหว่างทำ:** (1) dialog ของการ์ด 16 เดิมมี input ซ้ำอยู่ใน DOM ตลอด จึงนับได้ 2 เสมอ → เปลี่ยนเป็นสร้างตอนเปิด (ปิด 1 / เปิด 2 / ปิดอีก 1) (2) 5.6 รุ่นแรกออกแบบให้ backdrop ที่กำลัง fade บังการคลิก แต่ Chrome 158 + chromedriver คลิกทะลุได้ (3 รอบ) แม้ `elementFromPoint` คืนกล่อง dialog — ส่วน dialog ที่เปิดเต็มบังทุกครั้ง จึงเปลี่ยนกับดักเป็น "dialog ไม่ถูกปิด" และให้กล่อง dialog หายทันทีที่กด OK (3) 3.8 บนเครื่อง local ไม่ใส่การรอก็ผ่าน — พิสูจน์ด้วย `/api/test/config {"latencyMs":600}`: ไม่มีการรอ test template พัง, เฉลยผ่าน 4/4 (ตั้งกลับเป็น 0 แล้ว) (4) `check_keyword_calls.py` จับได้ว่า `history_keywords.resource` ใช้ `Lists Should Be Equal` โดยไม่ import Collections (ผ่านเพราะผู้เรียก import ทางอ้อม) → แก้แล้ว (5) comment ในเฉลย 5.5 ที่เขียนจากความจำ ("expected 0 arguments", "10 == '010'") ไม่ตรงกับที่วัด → แก้เป็นข้อความที่วัดได้

**Verification (ขั้นที่ 3):** nightly 139/139 สองรอบ (เดิม 116) · `tests/api` + `tests/loanlab` 17/17 และ `tests/ui` 29/29 หลังแก้ `shoplab_api.resource` · `--dryrun` ไฟล์ใหม่ 42 test (starter 5.5 พัง 1 ตามที่ตั้งใจ) · `check_keyword_calls.py solutions/workbook` 60 ไฟล์ 0 unknown · unit test ใน `tools/` 21/21 · `run_all.py`: structure, TOC, links, exam bank PASS · text lint 0 หลังปรับสคริปต์ · `compare_versions.py` 7 ไฟล์เทียบ HEAD: ไม่มีหัวข้อหาย (หัวข้อที่ "หาย" คือหัวระดับที่เปลี่ยนชั่วโมง) · grep รหัสเมนู 6 หลักจากต้นฉบับ 0 จุด

**ยังไม่ได้ทำ / ข้อจำกัด:** ยังไม่ได้ลองบน Linux/macOS · การ์ด 16–17 ทดลองบน Chrome 158 เท่านั้น · ไม่ได้เปิดเอกสาร Jenkins/Cypress เอง ใช้ web-fetch agent อ่านและยกข้อความมา · ยังไม่ commit

---

## 2026-12-13 — CL-029 · ยกเว้นกฎให้ทั้งโฟลเดอร์ `docs/` ของโปรเจกต์ต้นทาง และประเมินคู่มือ Robot 2 เล่ม (ยังไม่เขียนเนื้อหา)

**ที่มา:** ผู้ใช้ "ยกเว้นทั้งโฟลเดอร์ docs ฉันเป็นเจ้าของเนื้อหา" · ให้อ่าน handbook และ field manual ประเมินว่าอะไรคอร์สยังไม่มี/อะไรซ้ำกับ M11–M12 หรือ Workbook · ตัดตัวระบุของธนาคารแล้วเขียนตัวอย่างใหม่บน ShopLab/LoanLab · **เสนอรายการก่อนลงมือ**

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `CLAUDE.md` หัวข้อ Never | ยกเว้นเฉพาะ `exercises/` (2026-12-02) | ยกเว้น `exercises/` (2026-12-02) และ `docs/` (2026-12-13) · ส่วนอื่นของโปรเจกต์ยังห้าม · ต้องตัดตัวระบุธนาคาร/โปรเจกต์ก่อนเข้าคอร์ส | ผู้ใช้สั่ง และยืนยันว่าเป็นเจ้าของเนื้อหา | INP-002, INP-003 |
| 2 | `docs/audit/2026-12-13-robot-docs-import-assessment.md` (ใหม่) | – | ตารางรายหัวข้อของทั้งสองเล่ม (มีแล้ว/บางส่วน/ขาด/เฉพาะธนาคาร) · ข้อเสนอชุด A (แบบฝึกใหม่ 5 ข้อ ~10 ชม.) และชุด B (เสริมของเดิม 7 จุด) · รายการไม่นำเข้า · รายการตัวระบุที่ต้องตัด | ขั้นที่ 3 ของคำสั่ง: เสนอก่อนลงมือ | INP-002, INP-003 |
| 3 | `2. reference folder/references.md` | INP-002 = ใช้เฉพาะโครงบท | INP-002 เพิ่มผลประเมิน 2026-12-13 · เพิ่ม INP-003 field manual | บันทึกแหล่งใหม่ | – |
| 4 | `1. memory folder/fact-check-verdicts.csv` บรรทัด 154–157 (กฎของ CL-028) | `match` มีจุลภาคแต่ไม่ครอบด้วย `"` → คอลัมน์เลื่อน สถานะกลายเป็น `" 3.6"`, `" 3.3"`, `" 3.4"`, `" 6.2"` ใน 4 แถวของ queue | ครอบ `match` ด้วย `"` · เพิ่มกฎ `2026-12-13-robot-docs-import-assessment.md,*,skip` | บั๊กที่ CL-028 สร้างเอง ตรวจเจอจาก `by status` ใน run_all | – |
| 5 | `4. script folder/apply_verdicts.py`, `extract_claims.py` | ไม่ตรวจค่า status → กฎที่คอลัมน์เลื่อนเขียนสถานะมั่วลง queue และ extract คัดลอกค่าเสียนั้นต่อไปทุกรอบ | `apply_verdicts` พิมพ์ `BAD RULE` และข้ามกฎที่ status ไม่อยู่ในชุดที่ README กำหนด (todo/verified/corrected/outdated/unverifiable/internal/skip) · `extract_claims` รีเซ็ตแถวที่ status เสียเป็น todo | ปิดช่องไม่ให้เกิดซ้ำ (ขั้น 2 ของ workflow: ปรับสคริปต์แทนแก้มือ) · ทดลองแล้ว: กฎที่มีจุลภาคไม่ครอบ `"` ถูกตรวจเจอ | – |

**ผลประเมินโดยสรุป:** handbook ซ้ำกับคอร์สเกือบทั้งเล่ม (บท 01–22 เป็น "อ่านก่อน" ของ workbook อยู่แล้ว, บทหลังนำเข้าผ่าน `exercises/` แล้ว) เหลือของใหม่ในบท 31, 32 และ 2 เรื่องจากบท 23 · field manual มีของใหม่มากกว่า: XPath เชิงลึก, ตารางไฟล์ไหนใส่อะไร, แบบฟอร์มก่อนเพิ่มหน้าจอ, การย้ายโครง, กับดักไวยากรณ์ Robot และเทคนิคหน้างาน 5 ข้อที่ workbook ยังไม่มี

**สิ่งที่ตรวจพบระหว่างประเมิน:** ร่างแรกอ้างว่า LoanLab มีหัวคอลัมน์ที่ขึ้นต้นเหมือนกันในหน้าเดียวกัน (`Settled`/`Settlement`, `Reversals`/`Reversal reference`) — grep แอปแล้วพบว่าอยู่คนละหน้า แก้ข้อความใน A1 แล้วว่าต้องเพิ่มกรณีชนจริงใน `/lab`

**เครื่องมือ:** สคริปต์ชั่วคราวใน scratchpad (ไม่ใช่ไฟล์ของ repo เพราะอ่านไฟล์ภายนอก): `html_outline.py` (HTML → ข้อความ + โครงหัวข้อ) และ `chapter_profile.py` (ขนาด, สัดส่วนโค้ด, คำเฉพาะของต้นทางต่อบท) · grep 40 หัวข้อเทียบ M07/M11/M12/M15/M17/M18/workbook/keys

**ยังไม่ได้ทำ:** ไม่ได้เขียนเนื้อหาคอร์สใด ๆ · ยังไม่ได้อ่านบท 31, 32 ของ handbook แบบละเอียด (ดูแค่โครงหัวข้อ) · ข้อเท็จจริงเรื่อง Cypress/Jenkins CSP/RF 7 ยังไม่ได้ตรวจกับเอกสารทางการ · งาน CL-028 ยังไม่ commit

---

## 2026-12-13 — CL-028 · Robot Workbook 3.5, 3.6, 6.6: ชุด "ดัดแปลง" จาก `exercises/`

**ที่มา:** ผู้ใช้ "ทำชุดดัดแปลงที่เหลือต่อ" — 3 ชุดที่ CL-026 ประเมินว่า "ดัดแปลง": `web-demo/browser` (เทียบการรอ), `web-demo/pom` (Page Object 3 สไตล์), `csv-lib-demo` (ย้ายตรรกะเป็น Python library) จาก `exercises/` ของโปรเจกต์ต้นทาง ที่ได้รับยกเว้น (2026-12-02)
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):** เขียนใหม่ทั้งหมดบน ShopLab — ไม่ใช้เซิร์ฟเวอร์เดโมของต้นฉบับ (หน้า `/lab` และ `/login` ของ ShopLab มีพฤติกรรมเดียวกันอยู่แล้ว), ไม่ใช้คอลัมน์/ชื่อ report/ข้อความ error ของต้นฉบับ (ออกแบบข้อมูล "order cases" ใหม่) · แทรกเป็น 3.5, 3.6 (ต่อท้ายระดับ 3) และ 6.6 (ต่อท้ายระดับ 6) ไม่เปลี่ยนเลขแบบฝึกเดิมที่ assignments และ keys อ้างถึง · เคส "double click ระหว่าง mask" ของต้นฉบับตัดออกเพราะ ShopLab ใช้ปุ่ม disable แทน mask — แทนด้วยเคส "คลิกปุ่มที่ยัง disable" ซึ่งแสดงความต่างของสองไลบรารีได้ชัดกว่า

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/exercises/robot/workbook.md` | 9 ระดับ 41 แบบฝึก ~56 ชม. · ระดับ 3 = 8 ชม. · ระดับ 6 = 8 ชม. · "เครื่องมือ: ... ต่างกันที่ชื่อ keyword" | 44 แบบฝึก ~61 ชม. · เพิ่ม 3.5, 3.6 (ระดับ 3 = 11 ชม.) และ 6.6 (ระดับ 6 = 10 ชม.) · "เรื่องการรอต่างกันจริง ไม่ใช่แค่ชื่อ keyword: แบบฝึก 3.5 วัดให้เห็น" · แถวแผนที่บท 08, 11, 16, 19 · เช็กลิสต์ระดับ 3 และ 6 · ตารางไฟล์ | ข้อความเดิมว่า "ต่างกันที่ชื่อ keyword" ไม่จริงเรื่องการรอ (วัดแล้ว: 3 ใน 6 เคสให้ผลต่างกัน — D, E, F) | REF-022, REF-070, REF-134 |
| 2 | `tests/robot/exercises/L3_waits/` (ใหม่) | – | `sel_waits.robot`, `pw_waits.robot` 6 เคสต่อไลบรารี | starter 3.5 | REF-022, REF-070 |
| 3 | `tests/robot/exercises/L3_pom/flat_login.robot` (ใหม่) | – | 4 test ของ `/login` แบบแบน | starter 3.6 | – |
| 4 | `tests/robot/exercises/L6_csv_logic/` (ใหม่) | – | `order_cases_keywords.resource` (ของเดิมที่ใช้ Evaluate), `order_cases_usage.robot`, `data/` 2 ไฟล์ปกติ, `data/bad/` 10 ไฟล์ผิด | starter 6.6 | REF-134 |
| 5 | `tests/robot/solutions/workbook/` | – | `L3_waits/` (2 ฉบับแก้), `L3_pom/` (`LoginPage.py` + 2 suite), `L6_csv_logic/` (`order_cases.py`, resource บาง, unit test 26 ตัว, `parity.robot`, `run_mutations.py`) | เฉลยที่รันได้ | REF-022, REF-134 |
| 6 | `solutions/workbook/L3_layers/locators/login_locators.resource`, `pages/login_keywords.resource` | ไม่มี locator และ keyword ของ error ใต้ช่อง | เพิ่ม `${LOGIN_FIELD_ERROR}`, `Submit Empty Login Form`, `Field Error Should Be` | สไตล์ "แยกชั้น" ของ 3.6 ใช้ชั้นของ 3.4 ซ้ำ — suite ของ 3.4 ยังผ่าน 3 รอบ | – |
| 7 | `solutions/workbook/tools/check_keyword_calls.py` | ข้าม `Resource ${VAR}` ทุกกรณีโดยไม่บอก → รายงาน keyword ของ resource นั้นว่า unknown | resolve `${CURDIR}`, `${/}` และค่า default ใน `*** Variables ***` ของไฟล์ · path ที่ตั้งได้แค่ตอนรัน → พิมพ์คำเตือนว่าไม่ได้ตรวจ | `parity.robot` import ของเดิมผ่านตัวแปร (เพื่อให้ `run_mutations.py` ชี้ไฟล์ได้) · ทดลองแล้ว: typo ผ่าน import แบบตัวแปรถูกจับ, path จาก command line ได้คำเตือน, starter 5.4 ยังถูกจับ | REF-134 |
| 8 | `docs/instructor/robot-workbook-keys.md` | ผลวัด 2026-12-02 (nightly 90) | ผลวัด 2026-12-13 (nightly 116/116 สองรอบ) + หัวข้อ 3.5 (ตารางผล 12 เคส), 3.6 (ตารางเปรียบเทียบ 4 มิติ), 6.6 (unit/parity/mutation + ต่อยอด) | เฉลยผู้สอน | REF-021, REF-022, REF-070, REF-134 |
| 9 | `docs/01-course-overview.md`, `docs/exercises/README.md`, `docs/exercises/robot/README.md`, M11 + M12 ท้ายบท, `tests/robot/exercises/README.md`, `solutions/workbook/README.md` | 41 แบบฝึก / 56 ชม. | 44 แบบฝึก / 61 ชม. + แถวไฟล์ใหม่ + หมายเหตุ `BROWSER_CHANNEL=chrome` | ดัชนีต้องตรงกับเนื้อหา | – |
| 10 | `2. reference folder/references.md` | REF-022 ไม่มีเรื่อง assertion retry | REF-022 เพิ่ม `retry_assertions_for` (ค่าเริ่ม 1 วินาที นับจากครั้งแรกที่ไม่ผ่าน) · เพิ่ม REF-134 BuiltIn/OperatingSystem/`utils/error.py` (source 7.5.1) | fact-check 3.5, 6.6 | REF-022, REF-134 |
| 11 | `1. memory folder/fact-check-verdicts.csv` | – | กฎ CL-028 14 ข้อ | todo 61 → 57 | REF-022 |

**สิ่งที่ค้นพบระหว่างทำ (บันทึกใน keys ใช้สอนได้):** (1) Browser library ที่ "รอเอง" พังกับงาน 2.5 วินาที เพราะ assertion ลองซ้ำแค่ 1 วินาที — เดโมต้นฉบับใช้ 1 วินาทีจึงไม่เห็นจุดนี้ (2) Selenium คลิกปุ่มที่ disable ไม่ error (3) Page Object แบบคลาส Python: log ไม่แสดงขั้นตอนย่อย และ **ไม่ได้ screenshot ตอนพัง** เพราะเรียก SeleniumLibrary ตรง ๆ ข้าม run_on_failure (4) `--variable` เปลี่ยน locator ของแบบแยกชั้นได้ แต่ไม่ถึงค่าคงที่ในคลาส (5) `Run Keyword And Expect Error` กับข้อความที่มี `['...']` ไม่ตรงแบบ glob — starter รุ่นแรกพังเพราะจุดนี้ แก้ด้วย `STARTS:` (6) ของเดิมนับเลขบรรทัดหลังตัดแถวว่าง (ผิดเมื่อมีแถวว่างก่อนจุดผิด) และรับเลขไทย `๓` — เก็บเป็นโจทย์ต่อยอด ไม่แก้เงียบ ๆ

**การตรวจ (ขั้น 3):** starter 3.5 รัน 3 รอบต่อไลบรารี ผลเหมือนกันทุกรอบ · ฉบับแก้ 3.5 ผ่าน 5/5 รอบ · 3.6 ทั้งสามแบบ 4/4 และเฉลย + suite 3.4 ผ่าน 3/3 รอบ · 6.6 unit 26/26, parity 14/14, mutation 8/8 จับได้ และพิสูจน์ว่ารายงานบั๊กที่หลุดได้ (isdigit → isdecimal = survived, exit 1) · สลับ `Resource` ของ usage suite เป็นของใหม่ ผ่าน 3/3 ไม่มี WARN · `--dryrun` ไฟล์ใหม่ 45/45 · nightly 116/116 สองรอบ (ต้องตั้ง `SHOPLAB_PASS` และ `BROWSER_CHANNEL=chrome`) · `check_keyword_calls.py` 58 ไฟล์ 0 จุด · รหัสผ่านฝึกใน output ของไฟล์ใหม่ = 0 (183 จุดที่เจอเป็นของ suite เดิมตามที่ 7.5 บันทึกไว้) · `run_all.py` PASS ทุกด่าน · `compare_versions.py` workbook 4445 → 5081 คำ similarity 92.4% (หัวข้อที่ "หาย" คือหัวระดับ 3/6 ที่เปลี่ยนชั่วโมง), keys 2412 → 3084 คำ · ค้นชื่อระบบ ชื่อธนาคาร และคำว่า ธนาคาร/feed file/report_0 ในไฟล์ใหม่ = 0
**ยังไม่ได้ทำ:** ไม่ได้รันบน Linux/macOS · Browser library รันกับ Chrome ที่ติดตั้ง (`BROWSER_CHANNEL=chrome`) ไม่ได้ลอง bundled Chromium · ไม่ได้ทดลองกับผู้เรียน · ยังไม่ commit

---

## 2026-12-02 — CL-027 · Robot Workbook ระดับ 8: pabot, วัด flaky, ด่านกันพลาด, ตัดสินว่าจะ automate อะไร

**ที่มา:** ผู้ใช้ "ทำชุดแนะนำ แล้วปรับปรุงเนื้อหาแบบฝึกการทำ Robot Framework" ต่อจาก CL-026 · ชุดแนะนำ = 4 ชุดที่ประเมินว่า "นำเข้า" (pabot-demo, flaky, safety, automate) จาก `exercises/` ของโปรเจกต์ต้นทาง ที่ได้รับยกเว้น
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):** ไม่คัดลอกไฟล์ตรง ๆ แต่ **เขียนใหม่ให้เข้ากับคอร์ส** — ผูกกับ ShopLab/LoanLab และ starter เดิม (`L5_flaky.robot`), ใช้ `unittest` แทน `pytest` (venv ไม่มี pytest), สคริปต์ Python แทน shell (คอร์สใช้ Windows), ข้อความในโค้ดเป็นอังกฤษตามสไตล์ไฟล์ Robot ของคอร์ส, ไฟล์สถานะเขียนลง `results/l8-state/` ที่ git-ignore อยู่แล้ว · ไม่นำเข้า `web-demo/browser`, `pom`, `csv-lib-demo`, `teaching`, `pyramid`, `parity` (ตามผลประเมิน CL-026) · เป็นระดับใหม่แทนการแทรกในระดับเดิม เพราะเลขแบบฝึกเดิมถูกอ้างจาก assignments และ keys

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/exercises/robot/workbook.md` | 8 ระดับ 34 แบบฝึก ~48 ชม. | เพิ่ม "ระดับ 8 — รันขนาน วัดความเสถียร และตัดสินใจระดับทีม" 8.1–8.7 (9 ระดับ 41 แบบฝึก ~56 ชม.) + แถวในแผนที่บท, ตลาดงาน (CI/CD → ระดับ 8), ตารางไฟล์ | M12 สอน pabot แต่ไม่มีแบบฝึก lock/value set/run-once/ordering · M17/M16/M05 ไม่มีแบบฝึกฝั่ง Robot | REF-023, REF-133 |
| 2 | `tests/robot/exercises/L8_parallel/` (ใหม่) | – | starter `split/`, `shared/`, `accounts/`, `once/`, `order/` + `libs/counter.py` | ไฟล์เริ่มต้นของ 8.1–8.4 | REF-023 |
| 3 | `tests/robot/exercises/L8_automate/candidates.csv` (ใหม่) | – | 6 เคส ShopLab/LoanLab ตัวเลขสมมติ | ไฟล์เริ่มต้นของ 8.7 แทนเคสของโปรเจกต์ต้นทาง | – |
| 4 | `tests/robot/solutions/workbook/` | – | `L8_parallel/` (lock, value set, pool id, run once, ordering), `L8_06_safety_guard.robot`, `resources/wb_safety.resource`, `tools/check_overlap.py`, `run_n.py`, `flake_rate.py`, `automate_score.py`, `test_automate_score.py` | เฉลยที่รันได้ | REF-023, REF-133 |
| 5 | `docs/instructor/robot-workbook-keys.md` | ระดับ 0–7 · nightly 80 | เพิ่มหัวข้อ "ระดับ 8" พร้อมตัวเลขที่วัด · nightly 90/90 | เฉลยผู้สอน | REF-023, REF-133 |
| 6 | M05 Lab 05.1, M12 Lab 12.4 + ท้ายบท, M16 Lab 16.3, M17 Lab 17.3, M11 ท้ายบท | ไม่มีลิงก์ | ลิงก์ไปแบบฝึก 8.7 / 8.1–8.4 / 8.6 / 8.5 · "34 แบบฝึก" → "41 แบบฝึก" | ให้ผู้เรียนเจอแบบฝึกจากโมดูล | – |
| 7 | `docs/01-course-overview.md`, `docs/exercises/README.md`, `docs/exercises/robot/README.md`, `tests/robot/exercises/README.md`, `tests/robot/solutions/README.md`, `solutions/workbook/README.md` | 34 แบบฝึก / 48 ชม. / ระดับ 1–7 | 41 แบบฝึก / 56 ชม. / ระดับ 1–8 + แถวไฟล์ใหม่ | ดัชนีต้องตรงกับเนื้อหา | – |
| 8 | `.gitignore` | – | `.pabotsuitenames` | pabot เขียนไฟล์นี้ลงโฟลเดอร์ที่รัน | – |
| 9 | `2. reference folder/references.md` | REF-023 partially verified 2026-11-10 | อ่านซ้ำ 2026-12-02: ordering, value set, run-once, parallel value, ตัวแปร pool id + สิ่งที่เอกสาร **ไม่ได้บอก** · เพิ่ม REF-133 NIST §7.2.4.1 (Wilson) | fact-check ระดับ 8 | REF-023, REF-133 |
| 10 | `1. memory folder/fact-check-verdicts.csv` | กฎ `robot-workbook.md` ไม่ match ไฟล์ที่ย้ายแล้วใน CL-025 | เพิ่มกฎ `robot/workbook.md` 3 ข้อเดิม + 9 ข้อของระดับ 8 | todo ลดจาก 109 → 61 | REF-130, REF-131, REF-132, REF-133 |

**สิ่งที่ค้นพบระหว่างทำ (บันทึกใน keys ใช้สอนได้):** (1) append log จากหลาย process บน Windows ทำบรรทัดหาย → ใช้ lock file และต้องรับ `PermissionError` (2) `Run Setup Only Once` กับ argument ที่เป็น path บน Windows → backslash หาย (3) ชื่อ suite `01_writer.robot` = "01 Writer" (Robot ตัดเลขนำหน้าเฉพาะ `__`) ordering ที่ชื่อไม่ตรงถูกข้ามโดยไม่ fail (4) lock ที่ไม่ปล่อยค้างจนกว่า process จะจบ — เอกสารไม่ได้บอก วัดเอง (5) พอร์ตที่ไม่มีคนฟังบน Windows ได้ `ConnectTimeout` ไม่ใช่ `ConnectionError`

**การตรวจ (ขั้น 3):** nightly 90/90 · `--dryrun` solutions 123/123 และ starter ระดับ 8 35/35 · `check_keyword_calls.py` 47 + 13 ไฟล์ 0 จุด · unittest 9/9 · ทุกชุด pabot รันซ้ำ 2–3 รอบ · `run_all.py` PASS ทุกด่าน (links 0, lint 0) · anchor ที่ลิงก์จาก M05/M12/M16/M17 ตรงกับหัวข้อ 4/4 · `compare_versions.py` workbook 3394 → 4445 คำ, หัวข้อเดิมไม่หาย ไม่สลับลำดับ, similarity 85.3% (ฉบับเดิมสร้างคืนจากไฟล์ปัจจุบันได้ 368 บรรทัดตรงกับก่อนแก้ เพราะ `docs/exercises/` ยังไม่อยู่ใน git) · ค้นชื่อระบบ ชื่อธนาคาร และคำว่า ธนาคาร/feed file ในไฟล์ใหม่ = 0
**ยังไม่ได้ทำ:** ไม่ได้รันบน Linux/macOS (ข้อความ error ของเคส "ไม่มีด่าน" อาจต่าง) · ไม่ได้ทดลองกับผู้เรียนจริง · ยังไม่ commit

---

## 2026-12-02 — CL-026 · ยกเว้นกฎเรื่องโปรเจกต์ต้นทางเฉพาะโฟลเดอร์ `exercises/` และประเมินว่านำมาเป็นแบบฝึกได้ไหม

**ที่มา:** ผู้ใช้ให้ดู `exercises` ของโปรเจกต์ต้นทาง ว่าเพิ่มเป็นแบบฝึกได้ไหม แล้วสั่ง "ยกเว้นกฎใน CLAUDE.md สำหรับโฟลเดอร์ exercises นี้" พร้อมแจ้งว่าเป็นเจ้าของเนื้อหา

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `CLAUDE.md` หัวข้อ Never | ห้ามใช้เนื้อหาจากโปรเจกต์ต้นทาง | เพิ่มข้อยกเว้นเฉพาะ `exercises/` ของโปรเจกต์ต้นทาง และให้ลบตัวระบุของธนาคาร/โปรเจกต์ก่อนนำเข้าคอร์ส | คำสั่งผู้ใช้ (ข้อลบตัวระบุเป็นเงื่อนไขที่ Claude เสนอเพิ่ม เพราะ repo เป็น public) | – |

**ผลประเมิน:** นำมาได้บางชุด (pabot, flake rate, safety guard, automate-or-not, wait strategy) · `csv-lib-demo` ต้องเปลี่ยนชื่อคอลัมน์/ตัวระบุก่อน · ไม่นำ `teaching/`, `pyramid/run_mutations.sh`, `parity/` (ผูกกับโปรเจกต์จริง) · **ยังไม่ได้คัดลอกเนื้อหาเข้าคอร์ส และยังไม่ได้รันโค้ดชุดใด**

---

## 2026-11-29 — CL-025 · จัดระเบียบโฟลเดอร์: แยก เนื้อหาเรียน / แบบฝึก / เฉลย / ตัวอย่าง และแยก Robot กับ Playwright

**ที่มา:** ผู้ใช้ "ช่วยจัดระเบียบไฟล์ โฟลเดอร์ไหนเป็นแบบฝึกหรือ assign ของ robot หรือ playwright โฟลเดอร์ไหนคือเนื้อหาเรียน ไว้อ่าน แสดงโฟลเดอร์ให้ชัดเจน"
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):** **ไม่ย้ายโค้ดที่รันได้และไฟล์ที่มีคนอ้างถึงอยู่แล้ว** เพราะ `tests/playwright/tests/exercises/`, `tests/robot/solutions/` และ `docs/assessments/` ถูกอ้างจาก M12, M15, M17, SA2, instructor keys, `package.json` และ `playwright.config.ts` (project `exercises`) — ย้ายแล้วต้องแก้ path หลายสิบจุดและเสี่ยงพัง CI ทั้งที่ได้ประโยชน์เท่ากับการติดป้าย · ใช้วิธี (1) ย้ายเฉพาะของใหม่ที่ยังไม่มีใครอ้าง (2) ใส่ README บอกบทบาทในทุกโฟลเดอร์ที่ปนกัน (3) ทำแผนที่เดียวที่ root และดัชนีแบบฝึก · ไม่แก้ CLAUDE.md (เป็นกติกาของผู้ใช้)

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/exercises/robot-workbook.md`, `robot-assignments.md` | วางปนกันที่ `docs/exercises/` | ย้ายเป็น `docs/exercises/robot/workbook.md`, `assignments.md` + แก้ลิงก์ภายในและลิงก์จาก overview, README, M11, M12, solutions README | ให้ฝั่ง Robot และ Playwright มีโฟลเดอร์ของตัวเองเท่ากัน | – |
| 2 | `docs/exercises/README.md` (ใหม่) | ไม่มีดัชนีรวม | ตาราง อ่าน → ทำ → ตรวจ · Robot · Playwright · งานไม่ผูกเครื่องมือ · ข้อตกลงเรื่องไฟล์ที่ "เป็นแบบฝึก" | จุดเริ่มเดียวสำหรับถามว่าแบบฝึกอยู่ไหน | – |
| 3 | `docs/exercises/robot/README.md`, `docs/exercises/playwright/README.md` (ใหม่) | – | ดัชนีฝั่งละหน้า · ฝั่ง Playwright ระบุตรงๆ ว่ายังไม่มี workbook แยกเล่ม | ไม่ให้ผู้อ่านเข้าใจว่าสองฝั่งมีของเท่ากัน | – |
| 4 | README ในโฟลเดอร์โค้ด: `tests/robot/{exercises,solutions,tests}/`, `tests/playwright/tests/` และ `tests/playwright/tests/exercises/` | ไม่มีป้ายบทบาท | แต่ละไฟล์บอกว่าเป็น starter / เฉลย (spoiler) / reference suite พร้อมคำสั่งรัน | โฟลเดอร์เหล่านี้ปนกันระหว่างแบบฝึก เฉลย และตัวอย่าง | – |
| 5 | `docs/instructor/README.md`, `docs/modules/README.md` (ใหม่) | – | ตารางเฉลยแยกตามเครื่องมือ · ตารางหัวข้อ → โมดูล | บอกบทบาทของโฟลเดอร์ 📖 กับ 🔑 | – |
| 6 | `README.md` หัวข้อ "โครงสร้าง Repository" | โครงเก่า (ไม่มี exercises, assessments, โฟลเดอร์ 1–4, freelance-qa-kit ฯลฯ) | แผนที่ใหม่ติดสัญลักษณ์ 📖 ✍️ 🔑 📦 🧪 🗂 + แถว "แบบฝึกและ Assignment" ในตารางเริ่มต้น | ผู้ใช้ขอให้แสดงโฟลเดอร์ให้ชัดเจน | – |

**ตรวจหลังแก้ (รันจริง):** `run_all.py` ผ่านทั้ง 7 ขั้น · ตรวจลิงก์สัมพัทธ์ของ 17 ไฟล์ที่แก้/สร้าง 151 ลิงก์ ไม่เสีย · Robot `--dryrun` ของ `tests` (ไม่รวม legacy) 50 test และ `solutions/workbook` 80 test ผ่าน (README ในโฟลเดอร์ไม่ถูก Robot อ่านเป็น suite) · Playwright `--list` ปกติ 172 test ใน 20 ไฟล์ และ `EXERCISES=1` 36 test ใน 5 ไฟล์ (เท่าเดิม) · คำสั่ง SA2 ที่เขียนใน README ทดลองแล้วด้วย `--list`
**ไม่ได้ทำ:** ไม่ได้ย้าย `docs/assessments/`, `tests/*/exercises/`, `tests/robot/solutions/` · ไม่ได้เขียน workbook ของ Playwright (ระบุเป็นช่องว่างในดัชนี) · ยังไม่ได้ commit

---

## 2026-11-29 — CL-024 · Robot Framework Workbook (0 → โปร) + Assignments + เฉลยที่รันได้

**ที่มา:** ผู้ใช้ "ช่วยทำแบบฝึกและ assign ของ robot-framework-handbook.html ... เริ่มต้น 0 ถึงระดับโปร โดยเน้นให้สามารถใช้ทำงานได้จริง ครอบคลุมทักษะที่ตลาดต้องการ" · handbook อยู่ที่ Downloads ของผู้ใช้ (INP-002)
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):** (1) handbook ระบุว่าตัวอย่างโค้ดมาจาก โปรเจกต์ต้นทาง ซึ่ง CLAUDE.md ห้ามใช้ → ใช้ handbook เพื่อจัดหัวข้อตามเลขบทเท่านั้น ไม่คัดลอกโค้ด ชื่อ ข้อมูล หรือหน้าจอ ทุกแบบฝึกใช้ ShopLab/LoanLab (2) UI ใช้ SeleniumLibrary ตาม handbook ส่วน M11–M12 ยังสอน Browser library — ระบุไว้ในหัวเอกสาร (3) เฉลยอยู่นอก `tests/robot/tests/` จึงไม่เข้า CI และ pabot เดิม (4) ไม่แก้ `resources/api/shoplab_api.resource` แม้พบว่าทำรหัสผ่านฝึกหลุดใน log เพราะ suite อ้างอิงอื่นใช้อยู่ — ทำเป็นแบบฝึก 7.5 แทน

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/exercises/robot/workbook.md` (ใหม่) | ไม่มีแบบฝึกที่ตรงกับ handbook | 8 ระดับ 34 แบบฝึก ~48 ชม. · แผนที่บท handbook 01–22 ↔ แบบฝึก · ตารางทักษะตลาดที่แยกระดับหลักฐาน · แต่ละแบบฝึกมี อ่านก่อน / โจทย์ / เกณฑ์ผ่านที่ตรวจได้ / คำใบ้ | ผู้ใช้ขอแบบฝึก 0 → โปร | REF-021, REF-128..132, INP-002 |
| 2 | `docs/exercises/robot/assignments.md` (ใหม่) | – | A1–A5 + Capstone: บริบทงานจริง, ขั้นต่ำ, สิ่งที่ต้องส่ง, rubric 100 คะแนน, คำสั่ง grader และรายชื่อบั๊กสำหรับผู้สอน | ผู้ใช้ขอ assign | – |
| 3 | `docs/instructor/robot-workbook-keys.md` (ใหม่) | – | เฉลยทุกแบบฝึก + ตัวเลขที่วัดได้จริง + ข้อผิดพลาดที่ผมเจอเองตอนทำเฉลย (ใช้สอนได้) + หมายเหตุให้คะแนน | ผู้สอนต้องตรวจงานได้ | REF-021 |
| 4 | `tests/robot/exercises/` (ใหม่ 5 ไฟล์) | – | starter: ไวยากรณ์พัง 5 จุด, UI แบบไฟล์เดียวที่ผิดทุกกฎ, suite flaky 5 แบบ, ชื่อ keyword ผิดใน TRY และในตัวแปร, ไฟล์ให้ review (anti-pattern ≥ 10) | แบบฝึกที่ต้องแก้ของจริงต้องมีไฟล์เริ่มต้น | – |
| 5 | `tests/robot/solutions/workbook/` (ใหม่) | – | เฉลยที่รันได้ 16 suite + resource, framework SeleniumLibrary แบบแยกชั้น, Python library 2 ตัว, listener, pre-run modifier, argument file 2 โปรไฟล์, `check_keyword_calls.py`, `run_with_rc.py`, pre-commit hook, Robocop config, CI job, Jenkinsfile + README spoiler | "ใช้ทำงานได้จริง" ต้องมีเฉลยที่รันผ่านจริง | REF-021, REF-128, REF-129 |
| 6 | M11, M12 (ก่อน Skills Checklist), `01-course-overview.md`, `README.md` | – | ลิงก์ไป workbook และ assignments · overview เพิ่มแถวภาคเสริม 48 ชม. | ให้ผู้เรียนเจอจากโมดูลหลัก | – |
| 7 | `references.md` | REF-021 partially verified | REF-021 verified สำหรับหัวข้อที่อ่าน (UG 7.5.1) · ใหม่ REF-128 Robocop docs, REF-129 DataDriver (source ที่ติดตั้ง), REF-130–131 ประกาศงานที่เปิดอ่านได้ (ทั้งคู่ปิดรับแล้ว), REF-132 ประกาศผ่านรายงานใน repo (candidate) · INP-002 handbook | อ่านต้นฉบับใน session นี้ | – |
| 8 | `fact-check-verdicts.csv` | – | 11 rules ของเอกสารใหม่ | todo ของเอกสารใหม่ = 0 | REF-021, REF-130..132 |

**ข้อเท็จจริงที่ทดลองเองบน RF 7.5.1 (ไม่ได้อ้างจากเอกสาร):** `--dryrun` ไม่ตรวจชื่อ keyword ใน TRY/EXCEPT (rc 0) แต่ตรวจนอก TRY (rc 1) · `Run Keyword And Expect Error` ไม่ดัก keyword timeout แต่ `TRY/EXCEPT` ดักได้ · `--dryrun` ตรวจชื่อ keyword แม้อยู่ใน `Run Keyword And Expect Error` · `--include` ใช้กับ test ที่ DataDriver สร้างไม่ได้ (ตรงกับเอกสารของ DataDriver) · tag pattern `R1ORR2` มี WARN ว่าจะเปลี่ยนใน RF 8 · listener อ่าน `${OUTPUT DIR}` ใน `close()` ไม่ได้ · console Windows cp1252 พิมพ์ ✗ ไม่ได้ · option ที่วางหลัง `-A` ถูกอ่านเป็น path · SQLite `mode=ro` ปฏิเสธ UPDATE · RequestsLibrary 0.9.7 log request body ทำให้ Secret ที่ unwrap แล้วหลุด
**ตรวจหลังแก้ (รันจริง):** nightly profile 80/80 (หลัง reset ข้อมูล) · `--dryrun` 80/80 · keyword checker 35 ไฟล์ 0 จุด และจับ starter ได้ · ชุด UI ระดับ 3 5 รอบติด 12/12 · ชุดแก้ flaky `--randomize tests` 5 รอบ + รันเดี่ยวทีละ test ผ่าน · grader: L4 API 10/10 บั๊ก LoanLab, L1–L2 3/3 (BUG-01, 05, 13) baseline เขียวทั้งคู่ · `run_all.py` ผ่านทั้ง 7 ขั้น (text lint พบคำซ้ำ 4 จุด แก้แล้ว)
**พบระหว่างทำ:** บัญชี `customer` ถูก lock (HTTP 423) จากการรัน test รหัสผิดซ้ำ (REQ-AUTH-05) → แก้ test ทุกตัวให้ใช้ user ใหม่ และ reset ShopLab · ทั้งชุดเจอรหัสผ่านฝึก 183 ครั้งใน output (ผ่าน `POST On Session` และ `Create Dictionary` ใน resource กลาง) ยกเว้น suite 1.3 ที่เป็น 0
**ไม่ได้ทำ / ข้อจำกัด:** (1) Robocop ไม่ได้ติดตั้ง → `team/robocop.toml` และด่านที่ 3 ของ pre-commit ยังไม่ได้รันจริง (2) CI job และ Jenkinsfile ไม่ได้รัน (ไม่มี Jenkins, job ไม่ได้ใส่ใน workflow) (3) หลักฐานตลาดงานมีน้อย: อ่านประกาศได้จริง 2 ฉบับและปิดรับแล้วทั้งคู่ ส่วนผลค้นหาอีกราว 20 ฉบับอ่านแค่บทสรุป (4) ยังไม่มีชุดอ้างอิงแบบ SeleniumLibrary สำหรับ Capstone ที่วัดครบ 13 บั๊ก (5) ยังไม่ได้ทดลองกับผู้เรียน (6) ยังไม่ได้ commit — งาน CL-023 รอบก่อนก็ยังไม่ได้ commit อยู่บน branch เดียวกัน

---

## 2026-11-28 — CL-023 · M01b: เพิ่มเนื้อหาสถาปัตยกรรม (§12–13) + ย้าย HTTP ของ CSV spec เข้า API client

**ที่มา:** ผู้ใช้ "ลงรายละเอียดเนื้อหา architecture มากอีกหน่อย และยังสอดคล้องกับเนื้อหาที่มี" · **ขอบเขต (Claude ตัดสินตามที่ได้รับมอบ):** คำว่า architecture กำกวม ตีความเป็น 2 ส่วนที่ M01b ยังขาดและไม่ซ้ำกับของเดิม — (1) สถาปัตยกรรมของระบบที่ทดสอบ ว่าแต่ละประเภททดสอบเข้าทางไหน (2) สถาปัตยกรรมของ automation ที่รันทั้ง 10 ประเภท · ไม่เขียนซ้ำ gTAA (M05 §5), layered architecture (M15 §2) และ pyramid (M04 §3) แต่ชี้ไปและแมปไฟล์จริงของ repo เข้ากับกรอบเหล่านั้น · หมายเหตุ: มี CL-021 สองรายการในไฟล์นี้ (อีกรายการมาจากอีก session) — รายการ M01b เดิมคือ "CL-021 ภาคเสริม M01b" ไม่ได้เปลี่ยนเลขเพราะอยู่ใน commit แล้ว

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `M01b` §12 (ใหม่) | ไม่มีเนื้อหาสถาปัตยกรรมของระบบ | นิยาม entry/control/observation point · แผนภาพสถาปัตยกรรม ShopLab/LoanLab ตรวจจากโค้ด (server.js, middleware.js, routes, loanlab/service.js, rules.js, db.js) · สิ่งที่ระบบ **ไม่มี** (scheduler, ระบบภายนอก, ไฟล์ feed ของ LoanLab) · ตารางชั้น ↔ ประเภท ↔ control/observation · ตามรอยคำขอชำระหนี้ 8 ขั้น · บั๊กอยู่ชั้นไหนต้องทดสอบชั้นนั้น (จาก bug catalogue) · ภาพสถาปัตยกรรมธนาคารทั่วไป (ระบุว่าเป็นภาพประกอบ ไม่ได้ยืนยันกับแหล่งทางการ) · คำถาม 8 ข้อก่อนวางแผน | ผู้ใช้ขอรายละเอียด architecture | REF-097 |
| 2 | `M01b` §13 (ใหม่) | – | แมป repo เข้า gTAA และ layer ของ M15 (Playwright และ Robot) · ตาราง 10 ประเภท ↔ ชั้น pyramid ↔ เครื่องมือใน repo · ออกแบบ adapter ของ batch/file · state ร่วมของระบบ → การแบ่ง project ของ test · ADR ย่อเรื่อง hook ตั้ง business date | ให้สอดคล้องกับ M04, M05, M15, M16 | REF-002, REF-097 |
| 3 | `M01b` ส่วนอื่น | เวลา 6 ชม. · 5 objectives · 4 labs · quiz 9 · §7 ไม่มี service-level test | เวลา 8 ชม. · 7 objectives · Lab 01b.5 (ตามรอย checkout) · quiz 14 พร้อมเฉลย · checklist +3 · §0 ชี้ไป §12–13 · §7 เพิ่ม `loanlab-service.test.js` เป็นตัวอย่าง component integration | เนื้อหาใหม่ต้องมี lab, quiz และ checklist ตามรูปแบบโมดูล | – |
| 4 | `tests/playwright/src/api/ShopLabApi.ts` | ไม่มี method ของ CSV และลบสินค้า | เพิ่ม `importProductsCsv`, `exportProductsCsv`, `deleteProduct` | spec ของ CSV เรียก HTTP ตรงในไฟล์ test ซึ่งขัดกฎ M15 §2 ข้อ 1 (ข้อที่ผมเขียนเองใน CL-021) — แก้ให้ตรงกับที่หลักสูตรสอน | – |
| 5 | `tests/playwright/tests/ui/file-interface.admin.spec.ts` | ใช้ `request` + header Bearer เอง และ helper ในไฟล์ | เรียกผ่าน `ShopLabApi` ทั้งหมด · cleanup ใน `afterEach` ล็อกอิน admin ใหม่ | เหตุผลเดียวกับข้อ 4 · พฤติกรรมที่ assert ไม่เปลี่ยน | – |
| 6 | `docs/01-course-overview.md` | M01b 6 ชม. | 8 ชม. | ตรงกับเวลาในโมดูล | – |
| 7 | `fact-check-verdicts.csv` | – | เพิ่ม 3 rules (gTAA → REF-002, pyramid → REF-097, ภาพธนาคารทั่วไป → internal พร้อมหมายเหตุ) | claim ใหม่ของ M01b ไม่ค้าง todo | REF-002, REF-097 |

**ตรวจหลังแก้ (รันจริง):** `run_all.py` ผ่านทั้ง 7 ขั้น · `audit_structure.py` M01b: 7 objectives, 5 labs, quiz 14 = เฉลย 14 · `text_lint` พบ "ที่ที่" 3 จุด (ในตาราง นิยาม) แก้เป็น "จุดที่" · `tsc --noEmit` ผ่าน · spec ที่แก้ `--repeat-each=3` ผ่าน 15/15 · สินค้า active ยัง 28 หลังรัน · ข้อความเรื่อง "ไม่พบการเรียก HTTP ขาออก" ตรวจด้วย grep ใน `practice-app/src` (fetch, http, axios, setInterval, cron)
**ไม่ผ่าน / ข้อจำกัด:** (1) `catalog.spec.ts:97` ('logged-in customer adds a product and the cart badge updates') ล้มซ้ำในการรันหลายรอบ และเมื่อรันเดี่ยวซ้ำ 8 ครั้งล้ม 1 ครั้ง (click timeout) — เป็นความไม่เสถียรที่มีอยู่เดิม ไม่เกี่ยวกับไฟล์ที่แก้ ยังไม่ได้หาสาเหตุ (2) ไม่มี test ของ rollback ใน `atomic()` เพราะไม่มี fault-injection hook — ระบุไว้ใน §12.3 เป็นตัวอย่าง testability ไม่ได้แก้แอป (3) ภาพสถาปัตยกรรมธนาคารทั่วไปใน §12.5 ไม่ได้ยืนยันกับแหล่งทางการ (4) ยังไม่ได้ commit

---

## 2026-11-28 — CL-022 · TCM generator + เปลี่ยนชื่อ test run log

**ที่มา:** ผู้ใช้สั่ง "สร้างเลย" ตามข้อเสนอใน CL-021 · ใช้แนวคิดทั่วไปจากเทมเพลตภายนอก **โดยไม่คัดลอกเนื้อหา lookup หรือชื่อบุคคล** · ตัวอย่างข้อมูลเป็นเว็บจองคิวร้านทำเล็บ (ชุดเดียวกับเทมเพลต 03/04)

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `freelance-qa-kit/tcm-generator/tcm_build.py` (ใหม่, stdlib) | ไม่มี | อ่าน `conditions.csv` (Test Coverage Matrix), `steps.csv` (คลัง step), `scenarios.csv` (scenario + step matrix ติ๊ก `x` / `x\|expected`) → เขียน `test-cases.csv` (1 แถว/step + คอลัมน์ execution), `import-generic.csv`, `test-data-prep.csv`, `coverage.md`, `playwright/*.spec.ts` (`test.fixme` + `test.step`) · `--check` ตรวจอย่างเดียว | แก้จุดอ่อนของเทมเพลตแบบสูตร: ไม่ต้องใช้ Excel 365, เพิ่มแถว/คอลัมน์ได้, expected ต่อ scenario × step, ตรวจ condition ที่ยังไม่ถูกทดสอบ, มีคอลัมน์ผลการรัน | ISTQB CTFL v4.0.1 บทที่ 4 (EP, BVA, decision table) |
| 2 | `templates/05-tcm.csv` | ชื่อ "TCM" = Test Case Management | `templates/05-test-run-log.csv` (เนื้อหาเหมือนเดิม) · อัปเดตลิงก์ใน `README.md`, `04-test-cases.md` (เพิ่มหมายเหตุคำศัพท์), `08-report-coverage-matrix.md` | ในงานองค์กร TCM = Test Coverage Matrix · ไม่ให้ชื่อชนกัน | CL-021 |
| 3 | `freelance-qa-kit/README.md` | ไม่มีแถว generator | เพิ่มแถว `tcm-generator/` | – | – |

**ตรวจหลังแก้ (รันจริง):** ตัวอย่าง → 5 scenario, 26 step, 0 warning, coverage 10/10 ค่า · CSV ทั้ง 3 ไฟล์ไม่มีแถวคอลัมน์ไม่ครบ · expected override ของ negative case 3 จุดถูกต้อง · input ผิด 5 แบบ (enum, ค่า condition ไม่มี, ไม่มี step, เครื่องหมายผิด, ค่า condition ไม่ถูกใช้) → 5 error + 2 warning, exit 1 · spec ที่สร้าง: `tsc` ผ่าน, `playwright --list` 4 test, รันแล้ว 4 skipped (fixme) · `check_links.py freelance-qa-kit` 0 broken · ไม่มีการอ้าง `05-tcm` เหลือ
**ไม่ได้ทำ:** ยังไม่ได้ลอง import `import-generic.csv` เข้า Jira/Xray/TestRail จริง · ยังไม่ได้ commit

---

## 2026-11-28 — CL-021 · ศึกษาเทมเพลต TCM ภายนอก (ไม่มีการแก้ไฟล์ใน repo)

**ที่มา:** ผู้ใช้ส่งไฟล์ xlsx เทมเพลต TCM and Test Cases (V2.0) จากนอก repo ให้ศึกษาเพื่อนำมาใช้และต่อยอด · อ่านด้วย openpyxl ใน scratchpad ครบ 11 ชีต (คำแนะนำ, coverage matrix ของ condition, E2E scenario, step matrix, expected result, ตัวรวม test case, รูปแบบ import เข้า Jira 2 แบบ, revision, lookup)
**การตัดสินใจ:** เป็นเทมเพลตมาตรฐานภายในองค์กร มีรายชื่อระบบภายในและชื่อผู้จัดทำ → **ไม่คัดลอกเนื้อหา รายการ lookup หรือชื่อบุคคลเข้า repo** (repo มี remote บน GitHub) · นำเฉพาะ *แนวคิดทั่วไป* มาใช้ (condition list → scenario → step matrix แบบติ๊ก x → expected ต่อ step → แตกเป็น 1 แถวต่อ step → export เข้าเครื่องมือจัดการ test)
**ข้อสังเกตที่สำคัญต่อ kit (CL-020):** ในเทมเพลตนี้ "TCM" หมายถึง **Test Coverage Matrix** ขณะที่ `freelance-qa-kit/templates/05-tcm.csv` ใช้ TCM = Test Case Management — ควรปรับชื่อให้ไม่สับสน (รอผู้ใช้ตัดสินใจพร้อมงานต่อยอด)
**ไม่ได้ทำ:** ยังไม่ได้แก้ kit หรือสร้าง script ใหม่ · ไม่ได้เพิ่มใน `references.md` เพราะเป็นเอกสารภายใน ไม่ใช่แหล่งอ้างอิงสาธารณะ

---

## 2026-11-28 — CL-021 · ภาคเสริม M01b: 10 ประเภทการทดสอบในงานจริง + reference test ของ CSV interface

**ที่มา:** ผู้ใช้ส่งรายการ 10 ประเภท (Functional, UI, API, Database, Batch Process, File Interface, Integration, End-to-End, Regression, Automation) ถามว่ามีในเอกสารแล้วหรือยัง และขอให้ใส่รายละเอียด ตัวอย่าง และการประยุกต์ใช้ให้ครบ
**ผลตรวจก่อนแก้:** มีบางส่วนกระจายอยู่ — Functional/Regression (M01 §4, ย่อ), UI (M04, M07–M12), API (M13), Database (M14), Integration/E2E (M01 §4 ตาราง level, master Ch 1 §1.E), Automation (M05) · **Batch Process** มีเพียง 1 บรรทัด (M12 Real-world notes, M16 §2) และ **File Interface** มีเพียง 1 บรรทัด (M14 §5) · ไม่มีที่ใดอธิบายว่า 10 คำนี้อยู่คนละมิติของ ISTQB
**การตัดสินใจ (Claude ตัดสินตามที่ได้รับมอบ):** เขียนเป็นภาคเสริม `M01b` แทนการขยาย M01 — M01 เป็นบทพื้นฐาน 4 ชม. ถ้าเพิ่ม 10 หัวข้อเชิงลึกจะยาวเกือบ 5 เท่า · ไม่เปลี่ยนเลข module เดิม (ไม่กระทบลิงก์และ master curriculum) · test ใหม่อยู่ใน project `ui-admin` เพราะแก้ข้อมูลสินค้าที่ test อื่นนับ

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/modules/M01b-test-types-in-practice.md` (ใหม่) | ไม่มี | โมดูลเต็มรูปแบบ: §0 แผนที่ 10 ประเภท ↔ มิติของ ISTQB (test type / ช่องทาง / test level / change-related / tool) · §1–10 ทุกประเภทมี นิยาม → checklist → ตัวอย่าง ShopLab/LoanLab → การประยุกต์ใช้ → ข้อผิดพลาดที่พบบ่อย → โมดูลที่เรียนต่อ · §11 worked example ฟีเจอร์ชำระหนี้ผ่าน 10 มุมมอง · Lab 4 ชุด · quiz 9 ข้อพร้อมเฉลย · checklist · real-world notes | ผู้ใช้ขอรายละเอียดครบทุกประเภท · Batch และ File Interface ยังไม่มีเนื้อหา | REF-097, REF-126, REF-127 |
| 2 | M01b §0 | – | ระบุว่า UI/API/DB/Batch/File ไม่ใช่ test type ใน syllabus (การจัดกลุ่มของหลักสูตร) · E2E ไม่ใช่ test level แยก · Regression เป็น change-related testing · Automation เป็นวิธีรัน | กันผู้เรียนตอบผิดเมื่อถูกถามตามภาษา ISTQB | REF-097 §2.2.1–2.2.3, §5.1.6, §6 |
| 3 | M01b §4 SQL | – | query reconciliation (ledger = outstanding) และ integrity (reversal ชี้ PAYMENT ที่มีจริง) | รันกับ `practice-app/data/shoplab.db` แบบ read-only ได้ 0 แถวทั้งคู่ (17 loans) | – |
| 4 | M01b §5 Batch | – | checklist 9 ด้าน + test B-01..B-06 ของ LoanLab EOD + ขั้นตอน 6 ขั้น · ระบุว่า EOD รันใน transaction เดียว (`atomic()` ใน `service.js`) | นิยามจาก IBM · checklist เป็นแนวปฏิบัติของหลักสูตร (IBM ไม่ได้กล่าวถึง restart/rerun) | REF-127 |
| 5 | M01b §6 File interface | – | กฎ CSV ตาม RFC 4180 (ระบุว่าเป็น Informational) · checklist 8 ด้าน · FI-01..FI-05 · ข้อสังเกต 4 ข้อเทียบโค้ด import/export กับ RFC · ตัวอย่าง fixed-width พร้อม header/trailer (ไฟล์สมมติ) | ข้อสังเกตข้อ 4 (เลขบรรทัดผิดเมื่อมีบรรทัดว่าง) ทดลองกับ API จริงแล้ว: แถวผิดบรรทัด 3 ได้ `line: 2` — ไม่ได้แก้แอป ใช้เป็นโจทย์ bug report ใน Lab 01b.3 | REF-126 |
| 6 | `tests/playwright/tests/ui/file-interface.admin.spec.ts` (ใหม่) | REQ-ADM-03 (import/export CSV) ไม่มี test เลย | 5 tests: แถวถูก/ผิดพร้อมเลขบรรทัด, import ซ้ำ = update, ขาดคอลัมน์ = 400, ไม่มีไฟล์/ไม่ใช่ admin, export มี BOM + quoting ตาม RFC 4180 + จำนวน field เท่ากันทุกบรรทัด · soft-delete สินค้าที่สร้างหลังจบแต่ละ test | เป็นคำตอบอ้างอิงของ Lab 01b.3 และปิดช่องว่าง coverage | REF-126 |
| 7 | `docs/modules/M01-testing-fundamentals.md` §4 | – | กล่องลิงก์ไป M01b ก่อนหัวข้อ Static vs Dynamic | ให้ผู้เรียนเจอภาคเสริมจากบทหลัก | – |
| 8 | `docs/01-course-overview.md` | หัวข้อ "22 Modules · ~140 ชั่วโมง" | เพิ่มแถว M01b (6 ชม., P1) · หัวข้อ "22 Modules + ภาคเสริม M01b · ~140 ชั่วโมง ไม่รวมภาคเสริม" | ตารางโครงสร้างตรงกับไฟล์จริง | – |
| 9 | `docs/02-master-curriculum.md` content map 1.E · `README.md` ตาราง Level 1 | "M01 §4 + บทนี้" | "M01 §4, M01b (10 ประเภทในงานจริง) + บทนี้" · ลิงก์ M01b ใน README | – | – |
| 10 | `2. reference folder/references.md` | – | เพิ่ม REF-126 (RFC 4180), REF-127 (IBM batch processing) · REF-097 เพิ่มสิ่งที่อ่านซ้ำ 2026-11-28 (§2.2.1–2.2.3, §3.1.3, §5.1.6–5.1.7, §6.1–6.2) | อ่านต้นฉบับใน session นี้ (CTFL ด้วย pdftotext) | REF-097, REF-126, REF-127 |
| 11 | `1. memory folder/fact-check-verdicts.csv` | – | 24 rules ของ M01b | claim ใหม่ 39 ข้อ → todo ของ M01b = 0 | REF-097, REF-126 |

**แหล่งที่ลองแล้วใช้ไม่ได้:** ISTQB Glossary (glossary.istqb.org) — ทุกหน้าตอบ 200 แต่เนื้อหาว่าง (น่าจะเป็นแอป JavaScript) จึงไม่ได้อ้างนิยามจาก glossary
**ตรวจหลังแก้ (รันจริง):** `run_all.py` ผ่านทั้ง 7 ขั้น (structure 23 modules · M01b: 5 objectives, 4 labs, quiz 9 = เฉลย 9) · `compare_versions.py` M01 เดิม → ใหม่: similarity 98.2% เพิ่มเฉพาะลิงก์ · `tsc --noEmit` ผ่าน · test ใหม่ 5 ผ่าน · project `ui-admin` (admin.spec + test ใหม่) `--repeat-each=5` ผ่าน 55/55 · project `api` ผ่านเมื่อรันตามลำดับ dependency
**ไม่ผ่าน / ข้อจำกัด:** (1) รันชุด `api + ui + ui-admin` ตามลำดับ 3 รอบ แต่ละรอบล้ม 1 test คนละตัว — `admin.spec` สร้างสินค้า (รอบ 1), `catalog.spec` cart badge (รอบ 2), `auth.spec` required fields (รอบ 3) ทั้งสองตัวหลังอยู่ใน project `ui` ซึ่งไม่มีไฟล์ที่แก้ และ admin.spec ผ่านเมื่อรันซ้ำ 5 รอบ จึงน่าจะเป็นความไม่เสถียรของเครื่องนี้ (server ใช้ร่วมกับ session อื่น) — ยังไม่ได้พิสูจน์สาเหตุ (2) ต้องรันด้วย `PW_CHANNEL=chrome` เพราะ chromium headless shell ของ Playwright รุ่นนี้ไม่ได้ติดตั้งในเครื่อง (3) รันชุดทั้งหมดกับ server ที่เปิดค้างอยู่ — `global.setup` reset ข้อมูลของ server นั้น (4) Robot ไม่ได้รัน เพราะไม่ได้แก้ (5) ยังไม่ได้ commit

---

## 2026-11-28 — CL-020 · Freelance Pre-launch QA Kit (เทมเพลต + Playwright smoke)

**ที่มา:** ผู้ใช้ต้องการทำงาน freelance/startup ตรวจเว็บที่สร้างด้วย AI ก่อนเปิดใช้ และขอเทมเพลต TCM, scenario, test case, intake form, checklist ตามความเสี่ยง, รายงาน 3 ชิ้น และ Playwright smoke test · **ตำแหน่ง (Claude ตัดสินตามที่ได้รับมอบ):** โฟลเดอร์ใหม่ `freelance-qa-kit/` แยกจากเนื้อหาหลักสูตร (`docs/templates/` ยังเป็นเทมเพลตของคอร์ส ไม่ได้แก้) · ไม่ได้แก้ ShopLab, LoanLab หรือ test เดิม

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `freelance-qa-kit/templates/01`–`08` (ใหม่) | ไม่มี | intake form, risk checklist (A–H), scenarios + exploratory charter, test cases, `05-tcm.csv` (UTF-8 BOM, 19 คอลัมน์), executive summary (Go/No-Go), findings (severity 4 ระดับ + prompt สั่ง AI แก้), coverage matrix | ใช้ ID เชื่อม R → SC → TC → F เพื่อ traceability · เขียน test case เฉพาะ risk สูงเพื่อไม่ให้เกินเวลา | ISTQB CTFL v4.0.1 §4.4.2, 5.2, 5.5 (อ่านในรอบวิจัย CL นี้ — ยังไม่ได้เพิ่มใน `references.md`) |
| 2 | `freelance-qa-kit/playwright-smoke/` (ใหม่) | ไม่มี | 5 spec: smoke, responsive 375px, axe A/AA, security-basics (secret scan รวม Supabase `service_role`, headers/cookies แบบรายงาน, HTTPS redirect, stack trace), critical-flow + access control/IDOR ตัวอย่าง · ตั้งค่าผ่าน `.env` (`process.loadEnvFile`, ไม่มี dotenv) | ใช้ซ้ำกับทุกลูกค้าโดยไม่แก้ไฟล์ test | Playwright docs (best practices, retries, accessibility) |
| 3 | `smoke.spec.ts` ระหว่างตรวจ | นับ console "Failed to load resource" และ `net::ERR_ABORTED` เป็นปัญหา → 4/4 หน้า ShopLab fail | ไม่นับสองกรณีนี้ ตัดสินปัญหาเครือข่ายจาก status ของ response (5xx, asset 404) | 401 จาก `/api/me` ของผู้ไม่ล็อกอินและ request ที่ถูกยกเลิกตอน redirect เป็นพฤติกรรมปกติ (false positive) | – |
| 4 | `playwright.config.ts` | ใช้ Chromium ที่ bundle มา (เครื่องนี้ยังไม่ได้ดาวน์โหลด build 1254) | รองรับ `PW_CHANNEL=chrome` | เหมือน config หลักของคอร์ส ไม่ต้องดาวน์โหลด browser | – |

**ตรวจหลังแก้ (รันจริง):** `tsc --noEmit` ผ่าน · กับ ShopLab บนเครื่อง (port 3001, Chrome): **18 ผ่าน, 2 ข้าม** (IDOR ไม่ได้ตั้ง URL, HTTPS ข้ามบน localhost) · `/a11y.html` → a11y test fail ถูกต้อง 6 violation · pattern secret ตรวจกับข้อความตัวอย่าง (แยก `service_role` จาก `anon` ได้) · CSV 6 แถว 19 คอลัมน์ครบ · `check_links.py freelance-qa-kit` 0 broken · ระหว่างตรวจใช้ junction `node_modules` ชี้ไป `tests/playwright/node_modules` แล้วลบออก
**ไม่ได้ทำ:** project `mobile-safari` (ยังไม่ได้ติดตั้ง WebKit) · ยังไม่ได้ลองกับเว็บที่สร้างด้วย AI จริง · แพ็กเกจ เพดานเวลา และรายการจุดอ่อนของเว็บ AI เป็นการออกแบบ ยังไม่ผ่านการวัดจากงานจริง · ยังไม่ได้ commit

---

## 2026-11-28 — CL-019 · ปรับ UX/UI ของหน้า LoanLab + accessibility test

**ที่มา:** ผู้ใช้ "อยากให้ปรับปรุงหน้า uxui ให้เรียบร้อย" · **ขอบเขต (Claude ตัดสินตามที่ได้รับมอบ):** แก้เฉพาะหน้า LoanLab 6 หน้า · **ไม่แตะหน้าและ CSS ของ ShopLab** เพราะหน้าเหล่านั้นเป็นเป้าหมายของ lab, locator ของผู้เรียน และ visual baseline อยู่แล้ว · ทุก `data-testid` เดิมคงอยู่ · ไม่ได้แก้ server หรือ API

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `public/loanlab/loanlab.css` ตาราง | เลขสัญญา เลขอ้างอิง เงิน และวันที่ตัดกลางคำ ("LN-" / "000002") | ทุก cell เป็น `nowrap` ตารางเลื่อนแนวนอนภายในการ์ด (`.ll-scroll`) · คอลัมน์ข้อความยาว (reason, holder) ใช้ `.ll-wrap` · หัวตารางสีอ่อนลง · select ในตารางกว้างตามเนื้อหา | อ่านเลขอ้างอิงได้ทั้งก้อน · หน้า Back Office เดิม select ถูกตัดเหลือ "FROZ" | – |
| 2 | เช่นเดียวกัน `.ll-facts` | คอลัมน์ป้ายกว้างตามเนื้อหา `<dl>` หลายก้อนในการ์ดเดียวไม่ตรงกัน | คอลัมน์ป้ายกว้างคงที่ 10.5rem (มือถือ 8.5rem) | ข้อมูลในหน้า Transaction Detail, Payment และ Reverse เรียงตรงกัน | – |
| 3 | เช่นเดียวกัน layout | footer ลอยกลางจอในหน้าที่เนื้อหาสั้น | body เป็น flex column ให้ footer อยู่ล่างสุด (มีผลเฉพาะหน้า LoanLab ที่โหลดไฟล์นี้) | – | – |
| 4 | `index.html` Account Overview | ข้อความ "Payment not available" ดันปุ่ม History ลงบรรทัดใหม่ | ป้ายสั้น "Not payable" ในแถวเดียวกับปุ่ม พร้อม tooltip บอกเหตุผล (Loan ปิดแล้ว / Account เป็น FROZEN ฯลฯ) | แถวสูงเท่ากัน อ่านง่าย · `data-testid="pay-unavailable"` คงเดิม | – |
| 5 | `loanlab.js` header | business date อยู่เฉพาะบางหน้า | ชิป 📅 business date ใน header ทุกหน้า (`data-testid="nav-business-date"`) · หน้า overview อัปเดตชิปหลังรัน EOD | วันทำการเป็นตัวกำหนดการชำระ reverse และ EOD ผู้ใช้ควรเห็นตลอด | LL-EOD-01 |
| 6 | `payment.html` | ไม่บอกช่วงยอดที่รับได้ใต้ช่อง amount | hint ใต้ช่อง (`data-testid="amount-hint"`, `aria-describedby`): "From ฿500.00 up to ฿x (full balance)" หรือ "Pay exactly ฿x to close the loan" เมื่อยอดต่ำกว่า 500 | ลดการกรอกผิดก่อนส่ง · ข้อความตาม LL-PAY-06 | LL-PAY-06 |
| 7 | `officer.html` | ฟอร์ม 2 ใบเป็น flex row | grid 2 คอลัมน์ที่ยุบเป็นคอลัมน์เดียวบนจอแคบ · ชื่อ holder ตัดบรรทัดได้ | – | – |
| 8 | `transaction.html`, `history.html`, `officer.html`, `index.html` | `style="overflow-x:auto"` และ margin แบบ inline | ใช้ class ใน `loanlab.css` | style อยู่ที่เดียว | – |
| 9 | `tests/playwright/tests/loanlab/accessibility.ui.spec.ts` (ใหม่) | ไม่มี a11y test ของ LoanLab | axe-core WCAG 2.1 AA: 6 หน้า (customer 4, officer 2) ต้องไม่มี violation ระดับ serious/critical | ใช้เกณฑ์เดียวกับหน้าหลักของ ShopLab | REQ-NFR-02 |

**ตรวจหลังแก้ (รันจริง):** ภาพหน้าจอในเบราว์เซอร์ที่ 1280px, 685px และ 375px (มือถือ) — ไม่มี horizontal scroll ระดับหน้า (`scrollWidth` 375 = `innerWidth` 375) · Playwright เต็มชุด 165 ผ่าน · a11y spec ใหม่ 3 ผ่าน · Robot `tests/loanlab` 6 ผ่าน · `run_all.py` ผ่านทุกขั้น
**แก้เพิ่มหลังผู้ใช้แจ้ง "เปิดหน้าอื่นไม่ได้" (2026-11-28):** (1) ต้นเหตุหลักคือ server ไม่ได้รัน — Claude ปิด preview server ตอนจบรอบก่อน จึงเปิดหน้าใดไม่ได้เลย · ตรวจด้วยการเรียกทุกหน้าและทุกลิงก์ภายในแอปผ่าน HTTP: ทุกหน้าได้ 200 (ยกเว้น `/api/admin/products/export.csv` = 401 ซึ่งถูกต้องเพราะต้องเป็น admin) และคลิกตามเส้นทางจริง ShopLab → LoanLab → login → Account Overview → History → Transaction → Back Office ได้ครบ (2) **`public/js/common.js`:** header ของ ShopLab ไม่มีลิงก์ไป LoanLab ต้องพิมพ์ URL เอง → เพิ่มลิงก์ "LoanLab" / "LoanLab สินเชื่อ" (`data-testid="nav-loanlab"`) ไม่มี test ใดนับลิงก์ใน header และยังไม่มี visual baseline ที่ commit ไว้ · Playwright 167 ผ่าน · Robot (ไม่รวม legacy) 50 ผ่าน
**ไม่ได้ทำ:** header บนมือถือยังกินพื้นที่ 4 แถว เพราะใช้ CSS ของ header ร่วมกับ ShopLab (แก้แล้วจะกระทบ ShopLab) · ยังไม่ได้ commit

---

## 2026-11-28 — CL-018 · คลังข้อสอบ Final Exam (90 ข้อ) + `exam_bank.py`

**ที่มา:** ผู้ใช้ "Final exam bank" (backlog P1 ข้อ 7) · การออกแบบ blueprint, ขอบเขตที่ยกเว้น และเกณฑ์จบเป็นการตัดสินใจของ Claude ตามที่ผู้ใช้มอบไว้ (2026-11-28) — ผู้ใช้เปลี่ยนได้

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/instructor/final-exam/` (ใหม่) | M22 §3 กำหนด "60 ข้อ, 90 นาที, ผ่าน 75%" แต่ไม่มีข้อสอบ | 6 ไฟล์ bank-A…F รวม 90 ข้อ (A 21 · B 15 · C 15 · D 12 · E 15 · F 12) ทุกข้อมี area/module/chapter/K-level/type/answer + เหตุผลที่อธิบายตัวลวง + อ้างอิงหัวข้อโมดูล/REF + README (blueprint, รูปแบบ, การให้คะแนน) | คลัง 1.5 เท่าของชุดสอบ ให้สุ่มได้หลายชุดและสอบซ่อมได้ · K-level แบบ ISTQB เน้น K3 เพราะเป็นหลักสูตรสายปฏิบัติ (K1 6 · K2 38 · K3 37 · K4 9) · ข้อ multi 5 ข้อ ให้คะแนนแบบต้องถูกครบ | REF-006, 007, 020, 022, 023, 027, 068, 069, 070, 072, 076, 081, 087, 088, 089, 090, 093, 094 |
| 2 | ขอบเขตข้อสอบ | – | ไม่มีข้อในหัวข้อ AC-01..AC-14 และ Ch 19 | เนื้อหาโมดูลยังไม่ได้แก้ตาม audit — ถ้าออกข้อสอบตามเอกสารทางการ ข้อสอบจะขัดกับสิ่งที่ผู้เรียนอ่าน · ถ้าออกตามโมดูล เฉลยจะผิดตามมาตรฐาน · `exam_bank.py check` เตือนเมื่อแตะหัวข้อเหล่านี้ | audit report §3 |
| 3 | ข้อ LoanLab F-06..F-12 | – | ทุก stem เขียน "ตามกฎของ LoanLab" + หมายเหตุหัวไฟล์ว่าเป็นระบบสมมติ · แจก REQUIREMENTS-LOANLAB.md ระหว่างสอบได้ | ห้ามนำเสนอกฎสมมติเป็นกฎธนาคารจริง (memory) · วัดการประยุกต์กฎ ไม่ใช่การท่อง | REQUIREMENTS-LOANLAB.md LL-PAY-05/06/11, LL-REV-04/07/09/10, LL-EOD-04 |
| 4 | `4. script folder/exam_bank.py` (ใหม่) | ไม่มี | `check` (ID, metadata, A–D, จำนวนคำตอบตามชนิด, เหตุผล+อ้างอิง, REF ใน references.md, module มีจริง, โควตา 1.5×, สัดส่วน K-level, หัวข้อที่ยกเว้น, ตัวอักษรตัวเลือกที่ไม่ได้เขียนว่า "ข้อ X") · `stats` · `build --seed N` สุ่มตามโควตา สลับตัวเลือก และแก้ตัวอักษรในตัวเลือก/เหตุผลให้ตรง | สร้างชุดสอบซ้ำได้ด้วย seed และตรวจคลังทุกครั้งที่แก้ · ระหว่างทดสอบพบว่าเหตุผล E-03 เขียน "(A, C)" ซึ่งสลับแล้วจะผิด → เพิ่มกติกา bare-letter และแก้ข้อความเป็น "ข้อ A, C" | – |
| 5 | `run_all.py`, script README | 6 ขั้น | เพิ่มขั้น "Final exam bank" | ตรวจคลังทุกครั้งที่รัน workflow | – |
| 6 | `.gitignore` | – | `exam-forms/` | ชุดสอบและเฉลยที่สร้างแล้วต้องไม่ถูก commit ลง repo สาธารณะ | – |
| 7 | `fact-check-verdicts.csv` | ไม่มีกฎสำหรับ final-exam | bank-*.md = `internal`, final-exam/README.md = `skip` | ตัวลวงในข้อสอบเป็นข้อความผิดโดยตั้งใจ ไม่ใช่ claim ของหลักสูตร (extract_claims ดึงไป 68 แถว) · ความถูกต้องของเฉลยตรวจด้วยขั้นที่ 3 แทน · todo ของคิวกลับเป็น 9 เท่าเดิม | – |
| 8 | M22 §3 | "เกณฑ์ผ่าน 75%" | "เกณฑ์ผ่าน 75% (45 จาก 60 ข้อ)" + ลิงก์คลังข้อสอบสำหรับผู้สอน | ให้ผู้สอนหาคลังได้จากโมดูล | – |
| 9 | `01-course-overview.md` §5 เกณฑ์จบ | "คะแนนรวม ≥ 75% และ Capstone ต้องจับบั๊ก … ≥ 10 จาก 13 ตัว" | เพิ่ม "และผ่าน Final Exam (ทฤษฎี 60 ข้อ) ≥ 75% ตาม M22" | M22 Skills checklist กำหนด "Final exam ≥ 75%" อยู่แล้ว แต่ตารางน้ำหนักคะแนนไม่มี final exam — ใช้เป็นเงื่อนไขผ่าน/ไม่ผ่าน ไม่เปลี่ยนน้ำหนัก 15/25/25/35 | – |
| 10 | `README.md` | แถว instructor มีแค่ bug-catalogue | เพิ่มแถวคลังข้อสอบ + exam_bank.py · โครงสร้างโฟลเดอร์ `instructor/` | ให้ค้นเจอ | – |

**Verification (ขั้นที่ 3):**
- `exam_bank.py check`: 90 ข้อ · 0 errors · 0 warnings · `run_all.py`: ทุกขั้น PASS (text lint พบ "รหัสรหัส" ใน D-03 → เขียนใหม่เป็น "เข้ารหัส (encrypt) รหัสผ่าน")
- สร้างชุดสอบ seed 1–50: ทุกชุด 60 ข้อไม่ซ้ำ และคำตอบหลังสลับชี้ไปที่ข้อความคำตอบเดิมทุกข้อ (0 mismatch) · ตรวจด้วยตาว่าเหตุผลของ E-03/D-07 ถูกแก้ตัวอักษรตามการสลับ
- รัน LoanLab API บนเครื่อง (test hooks): F-06 `BELOW_MINIMUM` · F-07 499.99 `BELOW_MINIMUM`, 500.00 ผ่าน, 10,000.00 ผ่านและปิดสัญญา, 10,000.01 `OVERPAYMENT` · F-08 reverse 400 ผ่าน, 700 `EXCEEDS_REVERSIBLE_AMOUNT`, รายการเดิม `PARTIALLY_REVERSED` · F-09 `ACCOUNT_NOT_ACTIVE` · F-10 EOD ศุกร์ 2026-01-09 → P1 settle 2026-01-12, P2 (reverse ครบ) null · F-12 `DUPLICATE_REVERSAL` / สำเร็จเมื่อ reference ต่าง / `ALREADY_REVERSED` — ตรงเฉลยทั้งหมด · reset ข้อมูล LoanLab หลังทดสอบ (business date กลับเป็น 2026-01-05)
- C-04: หน้า `/lab` มีปุ่ม "Start" และ "Start progress" จริง · หัวข้อ § ที่อ้างในเหตุผลตรวจกับหัวข้อจริงของ M09–M22 แล้วแก้ให้ตรง (เช่น D-06 → M11 §6, D-12 → M17 §6)

**ยังไม่ได้ทำ:** ทดลองกับผู้เรียน (ความยาก, ค่าอำนาจจำแนก) · ผู้ตรวจภาษาไทย · ยังไม่ได้ commit

---

## 2026-11-28 — CL-017 · ตัดสินใจเรื่องค้างของ LoanLab (ผู้ใช้มอบให้ตัดสิน)

**ที่มา:** ผู้ใช้ 2026-11-28 — "อยากให้นายตัดสินใจในสิ่งที่สมควรทำ เพื่อให้เกิดประสิทธิภาพสูงสุดและพัฒนาให้ดียิ่งขึ้น" · การตัดสินใจทั้งหมดในรายการนี้เป็นของผู้สร้างระบบ (Claude) ตามที่ได้รับมอบ

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/02-master-curriculum.md` Lab 6.4 | "พร้อมทำบน LoanLab ยกเว้นหน้า Transfer ซึ่ง LoanLab v1 ไม่มี" | รายการหน้าใช้ Payment และ Back Office · หน้า Transfer ของ Roadmap ใช้หน้า Back Office แทน พร้อมเหตุผล · เพิ่ม reference `officer.ui.spec.ts` | **ตัดสินใจไม่สร้างหน้า Transfer:** LoanLab เป็นโดเมนสินเชื่อ การโอนต้องมีบัญชีเงินฝากซึ่งเป็นโดเมนใหม่ทั้งก้อน ได้ทักษะ automation เพิ่มน้อย ส่วนหน้า Back Office ฝึก form, select ที่เปลี่ยนตาม state และการยืนยันผลผ่าน API ได้ครบกว่า | INP-001 |
| 2 | เช่นเดียวกัน Practice Systems และ Open Items ข้อ 1 | "ไม่มีหน้า Transfer" · "(รอกฎจากผู้สอน)" | "ไม่มีหน้า Transfer โดยตั้งใจ ... เพิ่มได้ภายหลังถ้าขยายไปมีบัญชีเงินฝาก" · ตัด Lab 6.4 ออกจากคอลัมน์ผล | สถานะตามการตัดสินใจ | – |
| 3 | เช่นเดียวกัน §2.5 ย่อหน้า "State transition ของรายการชำระ" | "(สถานะเป็นข้อสมมติของหลักสูตรใน Appendix A): `POSTED` → reverse → `REVERSED` เป็น valid transition เดียว ..." | ระบุว่าอิง**ข้อสมมติฉบับร่าง** ASM-01 และให้เทียบกับ `REQUIREMENTS-LOANLAB.md` §4 หลังทำ Lab 2.6 โดยไม่บอกคำตอบ | ข้อความเดิมขัดกับระบบที่สร้างจริง (มี partial reversal) ผู้เรียนที่ใช้เป็น oracle กับ LoanLab จะได้ผลผิด · **Appendix A หมวด B คงเป็นฉบับร่างโดยตั้งใจ** เพราะเป็นโจทย์ของ Lab 2.6 | – |
| 4 | `practice-app/REQUIREMENTS-LOANLAB.md` หัวเอกสารและหมวด 0 | "รายละเอียดระดับ `design` ข้ออื่น ... รอการ review" · ขอบเขตไม่กล่าวถึง Transfer | "รับเป็นกฎของ v1 เมื่อ 2026-11-28 (เจ้าของหลักสูตรมอบให้ผู้สร้างระบบตัดสิน · ทุกข้อมี test รองรับ)" · เพิ่ม "บัญชีเงินฝากกับการโอนเงิน" ในรายการนอกขอบเขต | **ตัดสินใจรับกฎระดับ design ทั้งหมด** เพราะสอดคล้องกันและมี unit/API/UI test ยืนยันแล้ว · ป้ายที่มายังเป็น `design` ตามจริง | – |
| 5 | CI shard (ไม่ได้แก้ไฟล์) | – | – | **ตัดสินใจไม่ปรับ workflow:** ตรวจแล้วพบว่า Playwright เก็บ project ที่มี dependent (`ui` → `ui-admin`, `loanlab` → `loanlab-eod`) ไว้ใน shard เดียวกันทั้งสาย จึงได้ shard 1/2 = 23 tests, 2/2 = 143 tests · ถ้าแยก `ui-admin` กับ `loanlab-eod` ไปรันเป็นขั้นที่สองด้วย `--no-deps` จะได้ 78 กับ 77 tests แต่ต้องเพิ่มขั้นใน workflow และแยกโฟลเดอร์ report/`test-results` ไม่ให้ขั้นที่สองลบ trace ของขั้นแรก · เวลาที่ประหยัดได้ราว 20 วินาทีต่อ run ขณะที่เวลาส่วนใหญ่ของ job อยู่ที่การติดตั้ง และ workflow นี้เป็นสื่อการสอนของ M18 ที่ควรอ่านง่าย · บันทึกไว้เป็นตัวอย่าง trade-off ของ sharding กับ project dependencies | – |

**ตรวจ:** `run_all.py` หลังแก้ผ่านทั้ง 6 ขั้น · fact-check `todo` 9 รายการเท่าเดิม

---

## 2026-11-28 — CL-016 · ยืนยันเกณฑ์ผ่าน capstone ของ LoanLab

**ที่มา:** ผู้ใช้ตัดสินใจเมื่อ 2026-11-28 — "ใช้เกณฑ์ 10 จาก 13 ตามที่เสนอ"

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `docs/02-master-curriculum.md` §20.7 เกณฑ์ผ่าน | "LoanLab: ชุดบั๊กมี 13 ตัว เกณฑ์ที่เสนอคือ 10 จาก 13 ตัวเท่ากับ ShopLab — รอผู้สอนยืนยัน" | "LoanLab: 10 จาก 13 ตัวของชุด `LL-BUG-01` ถึง `LL-BUG-13` วัดด้วย `tools/grade_suite.py --bugs loanlab` — ผู้สอนยืนยันเมื่อ 2026-11-28" | ผู้ใช้ยืนยัน | – |
| 2 | เช่นเดียวกัน Open Items ข้อ 1 | "· เกณฑ์ detection rate ของ LoanLab รอยืนยัน" และคอลัมน์ผล "Ch 20 (เกณฑ์ผ่าน)" | ตัดออก | ไม่ค้างแล้ว | – |
| 3 | `docs/instructor/bug-catalogue.md` หมวด LoanLab | – | เพิ่มบรรทัด "Capstone pass mark (LoanLab): detection ≥ 10 จาก 13" พร้อมวิธีวัด | ผู้สอนใช้ไฟล์นี้ให้คะแนน | – |

**ตรวจ:** `run_all.py` หลังแก้ผ่านทั้ง 6 ขั้น · fact-check `todo` 9 รายการเท่าเดิม

---

## 2026-11-23 — CL-015 · LoanLab back office, Postman, และแก้ test ของ ShopLab ที่ล้มแบบสุ่ม

**ที่มา:** งานที่ค้างจาก CL-014 · PR #1 (`feat/loanlab`) ถูก merge เข้า `main` แล้ว (`562ffb4`) · งานรอบนี้อยู่บน branch `feat/loanlab-officer`
**ผล CI ของ CL-014 บน GitHub (อ่านจาก Actions API แบบสาธารณะ):** 6 รอบบน commit `562ffb4` ผ่าน 4 ล้ม 2 — ทุกครั้งที่ล้มคือ job `playwright (2/2)` ขั้น "Run Playwright" ส่วน unit, robot, newman และ shard 1/2 ผ่านทุกรอบ · log ของ job อ่านไม่ได้ถ้าไม่ได้ sign in จึง**ยืนยันไม่ได้ว่า test ใดล้ม**

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `practice-app/public/loanlab/officer.html` (ใหม่) · `loanlab.js` | งานของ officer ทำได้ผ่าน API เท่านั้น | หน้า Back Office `/loanlab/officer`: รายการ Account ทุกคน, สร้าง Account, เปลี่ยนสถานะ (select แสดงเฉพาะ transition ที่อนุญาต), เปิด Loan ใต้ Account ที่ `ACTIVE` · ลิงก์ "Back Office" ใน header แสดงเฉพาะ officer | ปิด follow-up "officer UI" · ใช้ API เดิมทั้งหมด ไม่ได้แก้ server | LL-ACC-01..06, LL-LOAN-01..03 |
| 2 | `practice-app/REQUIREMENTS-LOANLAB.md` | – | เพิ่ม LL-RPT-06 (หน้า Back Office) | requirement ของหน้าใหม่ | – |
| 3 | `tests/playwright/tests/loanlab/officer.ui.spec.ts` (ใหม่) | – | 3 tests: สร้าง Account → ACTIVE → เปิด Loan (ตรวจซ้ำผ่าน API) · ปิด Account ที่มียอดถูกปฏิเสธ · customer ไม่เห็นลิงก์และข้อมูล | reference test ของหน้าใหม่ | – |
| 4 | `tests/postman/ShopLab.postman_collection.json` | 13 requests | 22 requests: folder "06 LoanLab" (test hook, ชำระต่ำกว่าขั้นต่ำ, ชำระ 500, customer reverse = 403, officer partial reversal, duplicate = 409, ยอดไม่เปลี่ยน, history) · ตัวแปรใหม่ 6 ตัว · เพิ่มต่อท้ายโดยไม่จัดรูปแบบส่วนเดิมใหม่ | ปิด follow-up "Postman" · job `api-newman` ของ CI รันชุดนี้อยู่แล้ว | LL-PAY-06, LL-REV-01, LL-REV-07, LL-REV-09, LL-RPT-01 |
| 5 | `tests/playwright/playwright.config.ts` | CI reporter: list, html, junit | เพิ่ม `github` reporter | ทำให้ test ที่ล้มหรือ flaky ขึ้นเป็น annotation ที่อ่านได้จากหน้า run โดยไม่ต้องโหลด artifact — แก้ปัญหาที่หาสาเหตุ CI ล้มไม่ได้รอบนี้ | – |
| 6 | `tests/playwright/src/pages/RegisterPage.ts` (ShopLab) | `goto()` ของ BasePage | `goto()` รอจน checkbox interest จาก `/api/meta/register` อยู่ใน DOM | test `non-image avatar is rejected on the client` ล้ม 1 ครั้งในการรันเต็มชุดบนเครื่องนี้: หน้า register ผูก listener ของช่อง avatar หลังโหลด header และ meta แต่ test ใส่ไฟล์ทันทีหลัง goto (race) · เป็นตัวเต็งของ CI shard 2/2 ที่ล้ม แต่ยังพิสูจน์ไม่ได้ | – |
| 7 | `docs/02-master-curriculum.md` Open Items ข้อ 1 · `README.md` | "reference tests ของ LoanLab ยังไม่อยู่ใน CI" · README ไม่มี back office | "อยู่ใน CI แล้ว (2026-11-17)" · README เพิ่ม `/loanlab/officer` | สถานะจริง | – |

**ผลตรวจหลังแก้ (รันจริงบนเครื่องนี้):**
- unit 69 ผ่าน
- Playwright เต็มชุด 165 ผ่าน (`PW_CHANNEL=chrome`) · ก่อนแก้ข้อ 6 รอบหนึ่งได้ 158 ผ่าน 1 ล้ม (registration avatar)
- ทำซ้ำคำสั่งของ CI shard 2/2 (`CI=true`, 2 workers, retry 1) 5 รอบ — ผ่านทุกรอบ จึงทำซ้ำอาการของ CI บนเครื่องนี้ไม่ได้
- `loanlab` `--repeat-each=5` แบบ CI — 251 ผ่าน · `registration.spec` `--repeat-each=10` 6 workers หลังแก้ — 71 ผ่าน
- Robot 51 ผ่าน · newman 22 requests 47 assertions ผ่าน 0 ล้ม
- หน้า Back Office เปิดในเบราว์เซอร์ด้วยบัญชี admin แสดงครบ ไม่มี error ของหน้านั้นใน console
- `run_all.py` ผ่านทั้ง 6 ขั้น · fact-check `todo` 9 รายการเท่าเดิม

**ผล CI หลัง merge (PR #2 → `main` `de3d025`, 2026-11-27):** run ของ PR และของ push เข้า `main` ผ่านทุก job (unit, api-newman, robot, playwright 1/2 และ 2/2) · `github` reporter ทำงาน — annotation ของ shard 2/2 แจ้ง 143 passed ไม่มี flaky · ก่อนหน้านั้น `main` ผ่าน 7 รอบติดกัน (19–27 พ.ย.) จึงยังสรุปไม่ได้ว่าการแก้ race ของหน้า register คือสาเหตุ แต่ถ้าล้มอีก annotation จะบอกชื่อ test · ข้อสังเกต: shard 1/2 ได้ 23 tests ส่วน 2/2 ได้ 143 (แบ่งไม่สมดุล)

**ยังไม่ได้ทำ:** หน้า Transfer (ต้องการกฎจากผู้ใช้) · ยังไม่ได้ทดลองกับผู้เรียน

---

## 2026-11-16 — CL-014 · งานต่อเนื่องของ LoanLab (ยังไม่เสร็จ — หยุดเพราะ usage limit)

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `.github/workflows/test.yml` job `playwright` | `--project=api --project=ui --project=ui-admin` | เพิ่ม `--project=loanlab --project=loanlab-eod` | ให้ reference tests ของ LoanLab รันบน CI | – |

**ยังไม่ได้ยืนยัน:** ยังไม่ได้รันคำสั่งแบบ `--shard` บนเครื่องนี้ และยังไม่ได้ push จึงยังไม่เคยรันบน CI · ยังไม่ได้ commit
**ยังไม่ได้เริ่ม:** หน้าจอ officer (สร้าง Account, เปิด Loan, เปลี่ยนสถานะ) พร้อม Playwright test · request ของ LoanLab ใน Postman collection (newman ติดตั้งในเครื่องแล้ว) · หน้า Transfer ยังต้องการกฎจากผู้ใช้

---

## 2026-11-16 — CL-013 · สร้าง LoanLab (โมดูลฝึก Retail Lending & Payment) ใน practice-app

**ที่มา:** gap G-1 / ข้อเสนอ P0-1 ของรายงาน audit (CL-012) — Roadmap ใช้โดเมน Banking แต่ไม่มีระบบฝึก ทำให้ Lab 6.4, Lab 12.4 และ 20.B ติดสถานะ ⛔
**การยืนยัน requirement:** คำถามเปิด 8 ข้อของ Appendix A หมวด C ไม่ได้ตัดสินเอง — เสนอคำตอบทีละข้อและผู้ใช้ยืนยันเมื่อ 2026-11-11 · ผู้ใช้เลือกตามข้อเสนอ 7 ข้อ และเลือกต่างจากข้อเสนอ 1 ข้อ คือ Q5 **อนุญาต partial reversal** · คำตอบทั้งหมดอยู่ใน `practice-app/REQUIREMENTS-LOANLAB.md` หมวด 9 เท่านั้น ไม่ได้ใส่ใน Appendix A
**ขอบเขต:** โค้ดและเอกสารของระบบฝึก + แถวสถานะใน master curriculum — **ไม่ได้แก้ข้อความสอนใน 22 modules** · ไม่ได้ใช้เนื้อหาใดจาก โปรเจกต์ต้นทาง · ยังไม่ได้ commit

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `practice-app/REQUIREMENTS-LOANLAB.md` (ใหม่) | – | SRS ของ LoanLab: LL-ACC 7 ข้อ, LL-LOAN 6, LL-PAY 11 + decision table, LL-REV 10 + state table, LL-EOD 9, LL-SEC 4, LL-RPT 5, LL-TST 7 · ทุกข้อระบุที่มา (REQ/ASM ของ Appendix A, Q1–Q8 หรือ design) · หมวด 9 = คำตอบที่ยืนยันแล้ว | ต้องมี test basis ที่ไม่กำกวมก่อนสร้างระบบ | INP-001 (Roadmap Ch 2, 16), Appendix A |
| 2 | ผลของ Q5 ต่อข้อสมมติเดิม | ASM-01: สถานะ `POSTED`, `REVERSED` · ASM-02: reversal คืนยอดเท่ากับรายการเดิม | เพิ่มสถานะ `PARTIALLY_REVERSED` · reversal คืนยอดเท่ากับจำนวนที่ reverse · ใช้ `reference` ของคำขอระบุ duplicate (LL-REV-03, LL-REV-09 — **ผู้ใช้ยืนยันเมื่อ 2026-11-16** ที่มาในไฟล์ requirement เปลี่ยนจาก `design` เป็น `Q5+`) | ผู้ใช้เลือกให้ reverse บางส่วนได้ จึง reverse จำนวนเท่ากันสองครั้งอาจตั้งใจทั้งคู่ | – |
| 3 | `practice-app/src/loanlab/` (ใหม่): `rules.js`, `schema.js`, `service.js` | – | กฎเป็น pure function (เงินเป็นสตางค์จำนวนเต็ม) · ตาราง `ll_*` 5 ตาราง + seed · service ทำงานใน transaction เดียว | แยกกฎออกจาก I/O เพื่อ unit test ได้ ตามแบบ `pricing.js` | – |
| 4 | `practice-app/src/routes/loanlab.js`, `loanlab-testing.js` (ใหม่) · `server.js`, `db.js` | – | REST API 14 endpoints ใต้ `/api/loanlab/*` · test hooks 6 ตัวใต้ `/api/test/loanlab/*` ปิดเมื่อ `NODE_ENV=production` · `POST /api/test/reset` reset LoanLab ด้วย · ฐานข้อมูลเดิมที่ยังไม่มีตาราง LoanLab ถูกเติมให้โดยไม่ลบข้อมูล ShopLab | ข้อกำหนด testability ของ Appendix A หมวด D | – |
| 5 | `practice-app/src/config.js`, `routes/testing.js` | Bug catalogue มีชุดเดียว (`BUG-01..13`) | เพิ่ม `LOANLAB_BUGS` (`LL-BUG-01..13`) แยกชุด · `bugMode` และ `GRADING_BUGS` ใช้ได้กับทั้งสองชุด · `?reveal=1` เพิ่ม field `loanlabBugs` | ชุดของ ShopLab และคะแนนที่นับจากชุดนั้นต้องไม่เปลี่ยน | – |
| 6 | `practice-app/src/openapi.js` | 26 paths | 44 paths: เพิ่ม schema 10 ตัวและ path ของ LoanLab กับ test hooks | contract test และหน้า `/api-docs` | – |
| 7 | `practice-app/public/loanlab/` (ใหม่) | – | 5 หน้า: account overview, payment, payment history, transaction detail, reverse transaction + `loanlab.js`, `loanlab.css` · ใช้หน้า `/login` เดิม (`?next=/loanlab/`) · `data-testid` ทุก element ที่โต้ตอบได้ | หน้าจอตาม Roadmap Ch 5 · **ไม่ได้แก้หน้าและ CSS ของ ShopLab** เพื่อไม่ให้ visual baseline เปลี่ยน | INP-001 |
| 8 | `practice-app/test/loanlab-rules.test.js`, `loanlab-service.test.js` (ใหม่) | unit tests 16 ข้อ | 69 ข้อ (เพิ่ม 45 ข้อของกฎ และ 8 ข้อของ service บน SQLite ชั่วคราว) | Done criteria: unit test ของกฎ payment และ reversal | – |
| 9 | `tests/playwright/` (ใหม่): `src/api/LoanLabApi.ts`, `src/fixtures/loanlab.ts`, `src/pages/LoanLabPages.ts`, `src/data/loanlab.ts`, `tests/loanlab/*.spec.ts` 4 ไฟล์, `tests/loanlab-eod/eod.api.spec.ts` · แก้ `playwright.config.ts`, `package.json` | 110 tests | 162 tests: project `loanlab` (47 ข้อ รันขนาน) และ `loanlab-eod` (5 ข้อ รันหลังสุดแบบ serial) · script `npm run test:loanlab` | business date และ EOD เป็น state ร่วมของระบบ จึงแยก project แบบเดียวกับ `ui-admin` | – |
| 10 | `tests/robot/` (ใหม่): `resources/api/loanlab_api.resource`, `resources/pages/loanlab_page.resource`, `tests/loanlab/loanlab_acceptance.robot` · `.pabotsuitenames` เปลี่ยนเพราะมี suite ใหม่ | 45 tests | 51 tests: acceptance test แบบ BDD ผ่าน UI 1 ข้อ + API 5 ข้อ อยู่ในไฟล์เดียวเพื่อให้ปลอดภัยกับ pabot | Done criteria: acceptance test อย่างน้อย 1 ข้อ | – |
| 11 | `tools/grade_suite.py` | รับเฉพาะ `BUG-01..13` | รับ `LL-BUG-01..13` และ `--bugs loanlab` · `--bugs all` ยังหมายถึงชุด ShopLab เท่าเดิม | วัด detection rate ของ LoanLab ทีละบั๊ก | – |
| 12 | `docs/instructor/bug-catalogue.md` | มีเฉพาะ ShopLab | เพิ่มหมวด "⚠️ Spoiler — LoanLab Bug Catalogue" 13 แถว + teaching tips | เฉลยสำหรับผู้สอน แยกหมวดและติดป้าย spoiler | – |
| 13 | `docs/02-master-curriculum.md` Practice Systems | LoanLab "**ยังไม่ได้สร้าง**" | "พร้อมใช้ (v1 สร้าง 2026-11-14 · ยังไม่ได้ทดลองกับผู้เรียน)" + ข้อจำกัดของ v1 | สถานะจริง | – |
| 14 | เช่นเดียวกัน Lab 6.4 | "⛔ Blocked — ต้องมี LoanLab · ใช้ Lab 6.3 แทนชั่วคราว" | "พร้อมทำบน LoanLab ยกเว้นหน้า Transfer ซึ่ง LoanLab v1 ไม่มี" + reference spec | มี 5 จาก 6 หน้าของ Roadmap · Transfer อยู่นอก Appendix A | – |
| 15 | เช่นเดียวกัน Lab 12.4 | "⛔ Blocked — ต้องมี LoanLab" | "พร้อมทำบน LoanLab" + reference suite | สถานะจริง | – |
| 16 | เช่นเดียวกัน 20.B และตารางภาพรวม Ch 20 | "⛔ Blocked" · "⛔" | "🆕 Drafted — LoanLab v1 ครอบคลุมทั้ง 7 modules ..." · "🆕 บางส่วน" | ระบบพร้อม แต่ยังไม่ได้ทดลองกับผู้เรียน จึงไม่ใช้ ✅ | – |
| 17 | เช่นเดียวกัน Lab 8.5, Lab 10.5, หัวบท Ch 20, เกณฑ์ผ่าน 20.7, Open Items ข้อ 1 | ข้อความ "เมื่อมี LoanLab" / "กำหนดเมื่อสร้างชุดบั๊ก" | ชี้ไปที่ reference ของ LoanLab · เกณฑ์ที่เสนอ 10 จาก 13 "รอผู้สอนยืนยัน" | ให้ตรงสถานะจริง · เกณฑ์ผ่านเป็นการตัดสินใจของผู้สอน | – |
| 18 | เช่นเดียวกัน Appendix A | สถานะ "ระบบฝึกที่ยังไม่ได้สร้าง" · หมวด B "(ต้องยืนยันก่อนสร้างระบบ)" · หัวข้อ E "ระหว่างที่ยังไม่มี LoanLab" | ชี้ไปที่ requirement ฉบับยืนยันพร้อมคำเตือน spoiler · "(ฉบับร่างก่อน requirement review)" · "(สำหรับผู้เรียนที่ฝึกบน ShopLab มาก่อน)" · **หมวด A–D ไม่เปลี่ยน และหมวด C ยังไม่มีคำตอบ** | หมวด C ต้องคงเป็นโจทย์ของ Lab 2.6 | – |
| 19 | `README.md` | ไม่กล่าวถึง LoanLab · "unit tests ของ pricing (12 tests)" | เพิ่มลิงก์ requirement และย่อหน้า LoanLab · แก้คำอธิบาย unit tests | ผู้เรียนต้องหาทางเข้าได้ · ตัวเลขเดิมไม่ตรงแล้ว | – |
| 20 | `4. script folder/_common.py`, `content_inventory.py` | ตรวจเฉพาะ `practice-app/REQUIREMENTS.md` | รวม `REQUIREMENTS-LOANLAB.md` ใน links, text lint, claim extraction และ inventory | ไฟล์ requirement ใหม่ต้องผ่านเครื่องมือชุดเดียวกัน | – |
| 21 | `fact-check-verdicts.csv` · `glossary.md` · `project-context.md` | – | rule `internal` ของ `REQUIREMENTS-LOANLAB.md` และหมายเหตุของ bug catalogue · glossary: แก้ LoanLab, เพิ่ม Business date, EOD, Reversal · project-context: แถว LoanLab และวิธีรันบนเครื่องนี้ | – | – |

**ผลตรวจหลังแก้ (รันจริงบนเครื่องนี้ Windows, Node 24.12, Chrome ที่ติดตั้งในเครื่อง):**
- `npm test --prefix practice-app` — 69 ผ่าน 0 ล้ม
- `npx playwright test` (ต้องตั้ง `PW_CHANNEL=chrome` เพราะเครื่องนี้ไม่มี Chromium ของ Playwright) — 162 ผ่าน: ของ ShopLab เดิม 110 ข้อไม่ได้แก้ และ LoanLab 52 ข้อ
- `robot --outputdir results tests` (`BROWSER_CHANNEL=chrome`) — 51 ผ่าน: เดิม 45 + LoanLab 6 · `pabot --processes 4 --exclude legacy` — 50 ผ่าน
- `tools/grade_suite.py --bugs loanlab` (เปิดบั๊กทีละตัว): Playwright `loanlab` + `loanlab-eod` จับได้ 13/13 · Robot `tests/loanlab` จับได้ 13/13 · baseline เขียวทั้งคู่
- `NODE_ENV=production`: test hooks ทั้งของ ShopLab และ LoanLab ตอบ 404 · `/api/loanlab/accounts` ตอบ 401 เมื่อไม่ login
- ตรวจหน้าเว็บในเบราว์เซอร์: login → account overview → ชำระต่ำกว่าขั้นต่ำ (ถูกปฏิเสธ) → ชำระปิดหนี้ 300.00 (Loan เป็น `CLOSED`)
- `run_all.py` ผ่านทั้ง 6 ขั้น — links เสีย 0 · text lint 0 · fact-check queue 427 claims, `todo` 9 รายการเท่ากับก่อนแก้ (ไม่มีรายการของ LoanLab)
- `compare_versions.py`: master curriculum similarity 98.8% ไม่มีหัวข้อหายหรือสลับลำดับ · bug catalogue มีแต่ส่วนที่เพิ่ม

**แหล่งอ้างอิง:** ไม่มีแหล่งภายนอกเพิ่ม — กฎทั้งหมดมาจาก Roadmap (INP-001), Appendix A และคำยืนยันของผู้ใช้ · LoanLab เป็นโดเมนสมมติ ไม่ได้อ้างกฎของธนาคารจริงแห่งใด

**สิ่งที่ไม่ได้ทำและไม่ได้ยืนยัน:** ไม่มีหน้า Transfer (Roadmap Ch 5 ระบุไว้ แต่อยู่นอก Appendix A) · UI ไม่มีหน้าสำหรับสร้าง Account, เปิด Loan และเปลี่ยนสถานะ (ทำได้ผ่าน API) · CI (`.github/workflows/test.yml`) ยังรันเฉพาะ project `api`, `ui`, `ui-admin` ของ Playwright — suite ของ Robot จะถูก pabot รันเองเพราะอยู่ใต้ `tests/` · ยังไม่ได้รันบน Linux/CI และ Docker · Postman collection ไม่มี request ของ LoanLab · ยังไม่ได้ทดลองกับผู้เรียน · เกณฑ์ผ่าน 10 จาก 13 เป็นข้อเสนอ

**ข้อผิดพลาดระหว่างทำที่แก้แล้ว:** (1) ข้อความบั๊กใน `config.js` มี apostrophe ที่ไม่ได้ escape ทำให้แอป start ไม่ได้ — พบจาก smoke test แรก (2) patch ของ `playwright.config.ts` รอบแรกทำให้ regex ของ project เหลือ `[\/]` ซึ่งไม่ตรงกับ path บน Windows — แก้เป็น `[\\/]` ก่อนรัน (3) pabot รอบแรกล้ม 50 ข้อเพราะเรียก `robot.exe` ของ Python นอก venv — ไม่เกี่ยวกับโค้ด แก้โดยใส่ `Scripts` ของ venv ใน PATH

---

## 2026-11-10 — CL-012 · Content audit เทียบ Roadmap 16 Chapters + Master Curriculum v2.0

**ที่มา:** ผู้ใช้ส่ง Roadmap (`quality-engineering-test-automation-roadmap-revised.md`) และขอให้ audit เนื้อหาปัจจุบันก่อนรวมหลักสูตร
**ขอบเขตของรอบนี้:** สร้างเอกสารใหม่ 2 ฉบับและปรับเครื่องมือ — **ไม่ได้แก้ข้อความสอนใน 22 modules** (ข้อเสนอแก้ 14 รายการอยู่ในรายงาน รออนุมัติ)

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `2. reference folder/inputs/` (ใหม่) | – | สำเนา Roadmap ต้นฉบับ ไม่แก้ไข (INP-001) | ใช้เป็นเกณฑ์เทียบและให้ script อ่านได้ | – |
| 2 | `docs/audit/2026-11-10-content-audit-report.md` (ใหม่) | – | Content inventory · audit 149 แถวราย Chapter (Complete 71, Partial 47, Missing 19, Needs Correction 5, Outdated 3, Misplaced 2, Duplicate 2) · รายการแก้ AC-01..AC-14 · gap analysis · improvement proposal · technical validation | Phase 1, 2, 3, 5 ของคำขอ | REF-097..REF-125 |
| 3 | `docs/02-master-curriculum.md` (ใหม่) | – | 6 Parts, 20 Chapters (Roadmap 16 + 4 บท: Automation Strategy, Test Data & Environment, Non-functional, แยก Testing AI) · แต่ละบทมี 8 ส่วน · content map 189 แถว (✅ 124, ✏️ 11, 🆕 37, 📝 16, ⛔ 1) · Appendix A ร่างข้อกำหนด LoanLab · Appendix B mapping 22 modules · Reading list 6 หมวด | Phase 4, 6 | REF-097..REF-125 |
| 4 | เนื้อหาที่แก้จาก module เดิม (เขียนไว้ใน master curriculum เท่านั้น) | M01 §4: 4 test levels และ test types แบบ Functional/Non-functional/Structural/Change-related | 5 test levels และ 4 test types ตาม CTFL v4.0.1 · confirmation/regression แยกหัวข้อ | syllabus ที่ module อ้างเปลี่ยนการจัดกลุ่ม (AC-01, AC-02) | REF-097 |
| 5 | เช่นเดียวกัน | M01 §5: STLC 6 ขั้น | เพิ่ม test process 7 กลุ่มกิจกรรมของ ISTQB | หัวบทอ้าง CTFL แต่ใช้แบบจำลองอื่น (AC-03) | REF-097 |
| 6 | เช่นเดียวกัน | M02 §5: 0-switch → all invalid → 1-switch | all states · valid transitions (0-switch) · all transitions | ชื่อเกณฑ์ตาม syllabus (AC-04) | REF-097 |
| 7 | เช่นเดียวกัน | M11 §4: "command line > variable file/section > resource" | command line > Variable section > resource และ variable files ที่ import | ไม่ตรง User Guide (AC-05) | REF-106 |
| 8 | เช่นเดียวกัน | M12 §2: argument "เป็น string เสมอ (ถ้าไม่มี type hint)" · quiz: "Robot 4+" | ตัวแปรส่งตามชนิดจริง · แปลงตาม type hint หรือ default value ตั้งแต่ RF 3.1 | ไม่ตรง User Guide (AC-06, AC-07) | REF-107 |
| 9 | เช่นเดียวกัน | M12 §6: `result.longname` | `result.full_name` | RF 7.0 เพิ่ม `full_name` มาแทน (AC-08) | REF-074 |
| 10 | เช่นเดียวกัน | M18 §5: cache `~/.cache/ms-playwright` · M18 §3: worker ≈ จำนวน CPU core | ไม่ cache browser binaries · เริ่มที่ 1 worker แล้วขยายด้วย sharding | ไม่ตรงคำแนะนำของ Playwright (AC-09, AC-10) | REF-098 |
| 11 | เช่นเดียวกัน | overview §8: Python 3.10+ · §3: "~140 ชั่วโมง" | Python 3.11+ · 158 ชม. (170 รวม SA) | README ของ Browser library · ผลรวมจริงของตาราง (AC-11, AC-14) | REF-109 |
| 12 | เช่นเดียวกัน | M17 §1 ไม่มีนิยาม flaky ของ Playwright · M10 §4 ไม่มี "หนึ่งบัญชีต่อ worker" | เพิ่มทั้งสองข้อ | เติมให้ตรงเอกสาร (AC-12, AC-13) | REF-102, REF-103 |
| 13 | `4. script folder/content_inventory.py` (ใหม่) | – | รายการไฟล์เนื้อหาทั้งหมดพร้อมขนาดและสัญญาณโครงสร้าง | ขั้น inventory ก่อน audit | – |
| 14 | `4. script folder/roadmap_coverage.py` (ใหม่) | – | ค้นคำของหัวข้อ Roadmap 203 หัวข้อใน modules (หรือ `--corpus` อื่น) → `1. memory folder/roadmap-coverage.csv` | สัญญาณเชิงกลรอบแรก — ไม่ใช่สถานะ | – |
| 15 | `4. script folder/md_toc.py` (ใหม่) | – | สร้างและตรวจ TOC ระหว่าง marker | Table of Contents ของ master curriculum | – |
| 16 | `audit_structure.py` | ตรวจได้เฉพาะ module | เพิ่ม `--curriculum`: ทุกบทมี 8 ส่วนตามลำดับ, objectives ≥ 3, ทุกแถว content map มีสถานะ | ตรวจโครงสร้างเอกสารใหม่ | – |
| 17 | `check_links.py` | ลิงก์ที่มี `%20` ถูกรายงานว่าเสีย | ถอดรหัส URL ก่อนตรวจไฟล์ | โฟลเดอร์ของโครงการมีช่องว่างในชื่อ | – |
| 18 | `extract_claims.py`, `apply_verdicts.py` | claim ที่มี REF กำกับในบรรทัดยังต้องเขียน rule ทีละข้อ | เก็บ REF ในบรรทัดเป็น inline citation · verified อัตโนมัติเมื่อทุกแหล่งเป็น verified ใน `references.md` · ถ้าแหล่งยังเป็น candidate คงเป็น todo พร้อมชื่อแหล่ง | เอกสารใหม่อ้าง REF ในบรรทัด | – |
| 19 | `run_all.py` | 4 ขั้น | 6 ขั้น (เพิ่ม structure audit และ TOC ของ master curriculum) | – | – |
| 20 | `references.md` | 60 แหล่ง | 89 แถว: เพิ่ม REF-097..REF-125 (29 แหล่ง: 24 เปิดอ่านหรือดึงข้อความโดยตรง, 4 เล่มตรวจเฉพาะบรรณานุกรมผ่านผลค้นหา, 1 candidate) · REF-074 เปลี่ยนเป็นอ่านจากต้นฉบับ · เพิ่มหมวด Project inputs และ "ค้นหาแล้วไม่พบ" | Phase 5 | – |
| 21 | `glossary.md` | 33 คำ | เพิ่ม 6 คำ (Test condition, Product/Project risk, First-run pass rate, Golden dataset, Facade, LoanLab) | คำใหม่ใน master curriculum | REF-097 |
| 22 | `fact-check-verdicts.csv` | – | เพิ่ม rule ของเอกสารใหม่ 2 ฉบับ | – | – |

**ผลตรวจหลังแก้ (รันจริง):** `run_all.py` ผ่านทั้ง 6 ขั้น — modules 22/22 · master curriculum 20/20 บท · TOC ตรง · broken links 0 · text lint 0 (แก้ 6 จุดที่พบระหว่างทาง) · fact-check queue 396 claims: verified 91 (69 จาก inline citation), corrected 12, internal 24, skip 260, **todo 9**
**todo 9 รายการ:** 4 รายการคือข้อความที่เอกสารระบุเองว่ายังไม่ตรวจ (Use Case Testing, protocol ของ Playwright, Trace Viewer, เครื่องมือ AI evaluation) · 5 รายการอ้างแหล่งที่ยังเป็น candidate หรือ partially verified (REF-021, REF-023, REF-041, REF-044, REF-082)
**ความครบถ้วนเทียบ Roadmap:** `roadmap_coverage.py --corpus docs/02-master-curriculum.md` → 203 หัวข้อ ไม่มีหัวข้อใดที่หาคำไม่พบ (เป็นสัญญาณจากคำค้น ไม่ใช่หลักฐานว่าเนื้อหาครบ) · หลักคิด 6 ข้อ วิธีสอน 6 ขั้น และเกณฑ์ประเมิน 7 ข้อของ Roadmap ถูกคงไว้ในหัวข้อ Learning Philosophy
**สิ่งที่ไม่ได้ทำและไม่ได้ยืนยัน:** ไม่ได้รันชุดทดสอบซ้ำ · Docker และ k6 ยังไม่เคยรัน · หนังสือตรวจเฉพาะบรรณานุกรม · หนังสือ 2 เล่มที่ผู้ใช้ระบุค้นไม่พบ · ระบบฝึก Banking (LoanLab) และระบบที่มี LLM ยังไม่มี · ชั่วโมงเรียน 187 ชม. เป็นการประมาณ
**ข้อผิดพลาดระหว่างทำที่แก้แล้ว:** patch ของ `extract_claims.py` และ `apply_verdicts.py` รอบแรกเขียน `\b` ใน regex กลายเป็นอักขระ backspace ทำให้ inline citation ได้ 0 รายการ — พบจากผลรันและแก้แล้ว (หลังแก้ได้ 69) · rule ที่ไม่ถูกใช้ 10 ข้อใน `apply_verdicts.py` มีอยู่ก่อนรอบนี้ (ตรวจกับ HEAD แล้วได้ 10 เท่ากัน)

---

## 2026-11-10 — CL-011 · Skills Assessments 1–4 + grader วัดการจับบั๊ก

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `practice-app/src/config.js` | Bug Mode เปิด/ปิดได้ทั้ง 13 ตัวพร้อมกันเท่านั้น | env `GRADING_BUGS=BUG-xx[,..]` เปิดเฉพาะบั๊กที่ระบุ, suite ที่ถูกตรวจปิดไม่ได้, `/api/test/config` คืน `activeBugs`; แถบ BUG MODE ไม่แสดง | ให้ตรวจได้ว่า suite จับบั๊กแต่ละตัวได้หรือไม่ (mutation-style) และให้ SA1 ฝังบั๊ก 1 ตัวแบบไม่บอก | – |
| 2 | `practice-app/public/product.html` | BUG-09 (XSS) อ่านเฉพาะ `bugMode` | อ่าน `activeBugs` ด้วย | BUG-09 อยู่ฝั่ง browser จึงต้องรู้โหมด grading | – |
| 3 | `practice-app/test/config.test.js` (ใหม่) | – | 4 unit tests ของ grading mode | ยืนยันว่าเปิดแค่บั๊กที่ระบุและปิดไม่ได้ | – |
| 4 | `tools/grade_suite.py` (ใหม่) | – | รัน baseline + ทีละบั๊ก บน ShopLab ที่ start ใหม่ทุกรอบ (port/data dir แยก) → `report.md`, `result.json`, log ต่อรอบ | เกณฑ์ SA3 / Capstone (เดิมเป็นงาน roadmap v2.0 "auto-grading") | – |
| 5 | `docs/assessments/` (ใหม่) | หลักสูตรอ้างถึง SA1–SA4 แต่ไม่มีไฟล์ | README (กติกา/สภาพแวดล้อม/grader) + SA1–SA4 (โจทย์, งานที่ส่ง, rubric, เงื่อนไขบังคับ) | Backlog P1 #6 | – |
| 6 | SA2 Part A | – | `sa2-challenge.ts` (assertions) + `sa2-locators.spec.ts` (ผู้เรียน) + `sa2-locators.solution.spec.ts` (เฉลย) | ตรวจอัตโนมัติได้ ผู้เรียนแก้เฉพาะ locator | REF-071, REF-020 |
| 7 | `docs/instructor/assessment-keys.md` (ใหม่) | – | บั๊กที่ฝังใน SA1 (หลัก + สำรอง), ค่าเงิน decision table, เฉลย SA2, บั๊กในขอบเขต SA3, จุดอ่อนจริงของ reference Robot suite สำหรับ SA4 | answer key (repo public → ติดป้าย Spoiler) | – |
| 8 | Overview, README, `.gitignore` | – | ลิงก์ไป SA ทั้ง 4 + grader; ignore `grading/` | – | – |

**ผลที่ยืนยันด้วยการรันจริง:**
- Unit tests ShopLab: 16/16 (เพิ่ม 4)
- Grader กับ reference Playwright `--project=api`: baseline เขียว · จับได้ **10/13** — พลาด BUG-01, BUG-07, BUG-09
- Grader กับ `--project=ui` เฉพาะ 3 ตัวนั้น: baseline เขียว · จับได้ **3/3**; BUG-09 ถูกจับโดย test ที่ตั้งใจไว้ (`review text is shown as plain text`)
- SA2 เฉลย: **30/30** (10 ข้อ × 3 รอบ) · template ผู้เรียน: ล้ม 10/10 ตามตั้งใจ · `tsc` ผ่าน · ชุดปกติยังเป็น 110 tests
- ค่าเงินทุกค่าใน instructor key คำนวณด้วย `pricing.js` (R1–R9, SA2 Part B = total 1,923.11)

**ข้อจำกัด:**
- Grader กับ Robot (`tests/api`, BUG-10/BUG-12): baseline เขียว, จับได้ 2/2 และล้มที่ test ที่ตรงกับบั๊ก — แต่ยังไม่ได้รัน Robot ครบ 13 บั๊ก และ Playwright ทั้งชุดก็รันแยก (api 13 บั๊ก + ui 3 บั๊ก) ไม่ใช่ทั้งชุดในรอบเดียว
- SA1, SA3 Part 2–3 และ SA4 ตรวจด้วย rubric โดยผู้สอน ยังไม่มีตัวอย่างงานของผู้เรียนจริงมาทดลองให้คะแนน
- Grader ถือว่า "suite ล้ม = จับได้" จึงต้องดู baseline และ log ประกอบ (เขียนไว้ใน README ของ assessments)

---

## 2026-11-10 — CL-010 · Fact-check รอบที่ 2 (คิว 105 claims → todo 0)

**ขอบเขต:** (a) เปิดอ่านต้นฉบับโดยตรงของแหล่งที่รอบ 1 อ่านแค่สรุป (b) ตรวจพฤติกรรมเครื่องมือที่เขียนไว้ในโมดูล (c) แหล่งที่ยังเป็น candidate (d) ข้อเท็จจริงในข้อความธรรมดาที่สคริปต์จับไม่ได้
**ผลรวมแหล่งอ้างอิง:** 60 แหล่ง — ยืนยันแล้ว 46 · ยืนยันบางส่วน 4 · ถูกแทนที่ 2 · ยังไม่ได้เปิด 8 (หนังสือ 6 เล่มที่ไม่มีให้เปิด, บล็อก Google, ที่มา Marick)
**ผลคิว:** skip 61 · verified 22 · corrected 12 · internal 10 · todo 0

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | M02 §6 Pairwise | "…(ในข้อมูลอุปกรณ์การแพทย์ > 70%) … ไม่พบเกิน 6 ปัจจัย … ประมาณ **12–16 cases**" | ใช้เฉพาะที่หน้า NIST ระบุ (ส่วนใหญ่ 1–2 ปัจจัย; เกือบทั้งหมด 1–6 ปัจจัย) + ผลคำนวณจริง: 96 combination, 66 คู่, ชุด pairwise **12–15 cases** (ขั้นต่ำ 12) | ตัวเลข 70% **ไม่อยู่ใน abstract** และเปิด PDF ต้นฉบับไม่ได้ (ดาวน์โหลดได้เป็นหน้า HTML ของ archive) จึงถอดออกแทนที่จะอ้างลอยๆ; "12–16" คลาดจากที่คำนวณได้ | REF-060, REF-067 |
| 2 | M11 เฉลยข้อ 1 (`Fill Secret`) | "ค่าไม่ถูกเขียนลงใน log.html/output.xml" | ไม่บันทึกใน log ของ Robot **แต่ถ้าเปิด Playwright debug log ค่าลับจะโผล่เป็นข้อความธรรมดา** + 3 วิธีส่งค่า (`$var`, `%ENV`, ชนิด `Secret` ของ RF 7.4+) | ซอร์สของ Browser library v21.0.0 ระบุข้อยกเว้นนี้ — ข้อความเดิมเป็นจริงเพียงบางส่วนและอาจทำให้เข้าใจว่าปลอดภัยเสมอ | REF-022 |
| 3 | M18 §5 Docker | `mcr.microsoft.com/playwright:<version>-noble` | `…:v<version>-noble` (tag มี `v` นำหน้า) + ตรึงให้ตรงกับเวอร์ชัน Playwright | เอกสาร Playwright Docker ระบุรูปแบบ `v<version>-<codename>` | REF-091 |
| 4 | M05 ตารางเครื่องมือ (Cypress) | "multi-tab/iframe ข้าม origin จำกัด" | "ควบคุมได้ทีละ browser (หลาย tab ต้องใช้ plugin `@cypress/puppeteer`) · 1 superdomain ต่อ test (ข้าม origin ใช้ `cy.origin`)" | ข้อความเดิมคลุมเครือ/ไม่ตรงถ้อยคำของ trade-offs page; (ส่วน iframe ข้าม origin อ่านจาก trade-offs ไม่ได้จึงตัดออก) | REF-088 |
| 5 | M19 §3 Visual | "ปิด animation (`animations: 'disabled'`)" | เพิ่ม "ซึ่งเป็นค่าเริ่มต้นของ `toHaveScreenshot` อยู่แล้ว" | API reference ระบุว่า `"disabled"` เป็น default | REF-092 |
| 6 | 01-course-overview (CT-TAS) | "ต้องมี CTFL ก่อน" | "ต้องมี Foundation Level v4.0 หรือรุ่นก่อนหน้า และประสบการณ์ที่เหมาะสม" | ตามหน้า ISTQB (ยืนยันตรง) | REF-077 |
| 7 | M20 §5 (TMMi) | ระบุชื่อ 5 ระดับเป็นข้อเท็จจริง | เพิ่มว่า "ชื่อระดับอ้างจากแหล่งรอง ยังไม่ได้ตรวจกับเอกสาร TMMi Model ฉบับเต็ม" | หน้า tmmi.org ไม่ได้ระบุชื่อระดับ (แหล่งรองให้ชื่อ Measured / Management and Measurement ต่างกัน) | REF-082 |
| 8 | `3. asset folder/quotes.md` | Q1, Q2 สถานะ candidate | `verified (แหล่งรอง)` + ข้อควรระวัง: เลขหน้าของ Dijkstra ต่างกันตามฉบับ (EWD249 หน้า 7 ตาม Wikiquote; หน้า 6 ในฉบับ 1972); Myers อ้างจากบทวิจารณ์ (3rd ed. หน้า 6) ยังไม่ได้เปิดหนังสือ | ยืนยันได้เพียงว่าคำพูดมีที่มา ไม่ใช่ถ้อยคำเป๊ะจากต้นฉบับ | REF-096, REF-040 |

**ยืนยันแล้วว่าถูกต้อง (ไม่ต้องแก้):**
- **มาตรฐาน/เอกสารทางการ:** W3C WebDriver (Recommendation 5 มิ.ย. 2018, "derived from Selenium WebDriver") · RF 4.0 (ยกเลิก criticality, `--skiponfailure`, `--noncritical/--critical` เป็น alias ที่เลิกใช้) · RF 7.0 (`VAR`, `scope=SUITE`, วางจำหน่าย 11 ม.ค. 2024) · CT-TAS (Specialist; ข้อสอบ 40 ข้อ/ผ่าน 32/60 นาที) · RFCP (ผู้ออก Robot Framework Foundation, v1.1.0) · OpenAPI 3.0.3 + `nullable` · POUR ตามหน้า WAI · ISO 29119 (Part 1:2022; Parts 2–4:2021)
- **พฤติกรรมเครื่องมือ:** Playwright — sharding/blob/`merge-reports`, ตัวเลือกของ `toHaveScreenshot` (animations/fullPage/mask/maxDiffPixelRatio/maxDiffPixels/threshold), `page.clock.setFixedTime`, `expect.soft/poll/toPass/toHaveValues`, locators เป็น strict และ query DOM ใหม่ทุกครั้ง · pabot (`--processes`, `--testlevelsplit`, `Acquire Lock`, `Run Setup Only Once`) · k6 thresholds · axe tags · npm ci · Postman cookie jar · Browser library keywords
- **อื่นๆ:** นิยาม 2-value/3-value BVA ใน M02 ตรง ISTQB · ตัวอย่าง JS ใน M08 (`[3,1,10].sort()` → `[1,10,3]`, `0.1+0.2===0.3` → false) รันจริง · Luo et al. (3 สาเหตุหลัก) · Accelerate 4 metrics · Bossavit
- **ยืนยันจากการรันจริงของเรา:** `page.route(..., {times: 1})`, `protocolProfileBehavior.disableCookies`, ลำดับการทำงานของ pabot กับ venv

**Verification (ขั้นที่ 3):** `compare_versions.py` กับ backup — ไฟล์ที่แก้ 7 ไฟล์ + quotes.md เหมือนต้นฉบับ 98.1–99.7% (quotes.md 81% เพราะไฟล์เล็ก), ไม่มีหัวข้อหาย/เพิ่ม, ไม่มีตัวเลข "12–16" เหลือค้าง · `run_all.py` ผ่านทั้ง 4 ชุด

**ข้อจำกัดที่ยังเหลือ:**
- แหล่งที่ยืนยัน "via search summary": ISO 29119, Luo et al., Accelerate, ISTQB BVA white paper, TMMi/TPI NEXT, Healenium, mutation tools (Stryker/PIT/mutmut), Playwright MCP — เป็นเพียงว่า "มีอยู่จริงและตรงโดยรวม" ไม่ได้อ่านต้นฉบับเต็ม
- หนังสือ 6 เล่ม (REF-040…044, 047) ไม่ได้เปิด — หลักสูตรอ้างเป็นหลักการ/บรรณานุกรม ไม่ได้ยกข้อความตรง ยกเว้นคำพูด Myers (ดู quotes.md)
- ข้อความธรรมดาที่ไม่มีตัวเลข/ชื่อมาตรฐานยังตรวจได้เฉพาะที่สุ่มอ่าน (ประมาณ 20 ข้อ) ไม่ได้อ่านทั้งหมดทุกบรรทัด
- ภาษาไทยยังไม่ผ่านผู้ตรวจที่เป็นเจ้าของภาษา

---

## 2026-11-10 — CL-009 · ผู้ใช้ตัดสินใจ: เก็บ repo เป็น Public

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล |
|---|---|---|---|---|
| 1 | หัวไฟล์เฉลย 6 แห่ง (`README.md` บรรทัด 76, `docs/instructor/bug-catalogue.md`, `docs/instructor/exercise-keys.md`, `flaky.solution.spec.ts`, `06_pricing_datadriver.robot`) | "🔒 Instructor Only / อย่าแจกไฟล์นี้ / ผู้สอนเท่านั้น" | "⚠️ Spoiler … repo นี้เป็น public" + คำแนะนำให้ผู้เรียนลองเองก่อน หรือแจก repo ฉบับตัดเฉลยตอนสอนจริง | ข้อความเดิมไม่ตรงความจริงเมื่อ repo เป็น public — ทำให้ผู้สอนเข้าใจผิดว่าไฟล์ถูกซ่อน |

ไม่ได้ย้ายหรือลบไฟล์เฉลย (ผู้ใช้เลือกเก็บ public) · หมายเหตุสำหรับอนาคต: ถ้าจะซ่อนเฉลยภายหลัง ต้องเขียนประวัติ Git ใหม่ (ลบไฟล์ใน commit ใหม่ไม่พอ)

---

## 2026-11-10 — CL-008 · อ่านผล pipeline รอบแรก + แก้ Robot test ที่ไม่เสถียร

**ผล GitHub Actions (อ่านผ่าน API สาธารณะหลัง repo เป็น public):** run `757272b` = failure (เฉพาะ job `robot` ขั้น pabot; `unit`, `playwright` ×2, `api-newman` ผ่าน) · run `c26980a` = **success ทั้ง 5 jobs** (โค้ด test เหมือนกัน) → pipeline ใช้งานบน Linux ได้ แต่มี test ไม่เสถียรหนึ่งตัว
**หาสาเหตุ:** log/artifact ของ GitHub ต้องล็อกอิน (HTTP 403) จึงอ่านข้อความ error จริงไม่ได้ → จำลองบนเครื่องด้วย `pabot --processes 8` (CI มี CPU น้อยกว่า) → ล้ม **2/2 รอบ** ที่ test เดียว `Valid Customer Can Log In And Out`: `page.waitForNavigation: Timeout 10000ms exceeded` · **หมายเหตุ:** นี่คือการจำลองที่ให้อาการเดียวกัน ไม่ใช่การยืนยัน log ของรอบที่แดงจริงบน CI

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `tests/robot/resources/pages/login_page.resource` › `Log Out` | `Click ${NAV_LOGOUT}` แล้ว `Wait For Navigation ${BASE_URL}/login` | `Click` แล้ว `Get Url == ${BASE_URL}/login` + comment อธิบาย | เริ่มรอ **หลัง** action: ถ้าหน้าเปลี่ยนเสร็จก่อน keyword รอเก้อจน timeout; `Get Url` เป็น assertion ที่ retry | – |
| 2 | `tests/robot/tests/ui/01_login.robot` › `Admin Lands On Back Office` | `Wait For Navigation ${BASE_URL}/admin` หลัง `Submit Credentials` | `Get Url == ${BASE_URL}/admin` | รูปแบบเดียวกัน (ยังไม่เคยล้ม แต่เสี่ยง) | – |
| 3 | `docs/modules/M17-flaky-tests-debugging.md` §6 | ไม่มี | เพิ่มแถวกรณีศึกษา "เริ่มรอหลัง action" | ใช้เป็นตัวอย่างจริงของ race | – |

**ผลหลังแก้:** `pabot --processes 8` ×3 รอบ = **44/44 ผ่านทุกรอบ** (ก่อนแก้ล้ม 2/2) · Playwright ไม่ได้รันซ้ำเพราะไม่ได้แก้ไฟล์ฝั่งนั้น

---

## 2026-11-10 — CL-007 · เชื่อม GitHub และ push (ผู้ใช้ให้ repo)

| # | จุดที่ทำ | รายละเอียด |
|---|---|---|
| 1 | Remote | `origin` = `https://github.com/KerkaiwanMam/Lean-AutomteTest.git` (ใช้ชื่อตามที่ผู้ใช้ให้ทุกตัวอักษร — สะกด "Automte") |
| 2 | ตรวจก่อน push | `gh` ไม่ได้ติดตั้ง · API แบบไม่ล็อกอินตอบ 404 → repo เป็น private หรือไม่มี · `git ls-remote` (อ่านอย่างเดียว) ผ่านโดยไม่มี error และไม่มี ref → repo มีจริง เข้าถึงได้ และว่างเปล่า |
| 3 | Push | `git push -u origin main` สำเร็จ; `origin/main` = `757272b` (ตรวจด้วย ls-remote) · ไม่ได้ใช้ force |
| 4 | ผล pipeline | **ยังไม่เห็น** — เปิด github.com ใน browser pane ไม่ได้ (ไม่ได้รับอนุญาต) และไม่มี `gh`; ไม่ได้ดึง token จาก credential store มาเรียก API เอง |
| 5 | ความเสี่ยงที่ระบุไว้ | repo เป็น private จึงไม่เปิดเผย `docs/instructor/*`; ถ้าจะเปิดเป็น public ต้องย้ายไฟล์เฉลยออกก่อน |

---

## 2026-11-10 — CL-006 · Git commit แรก (ผู้ใช้สั่ง "Commit now")

| # | จุดที่ทำ | รายละเอียด |
|---|---|---|
| 1 | `git init -b main` | repo ใหม่ที่ root ของโปรเจกต์ |
| 2 | Commit `372325d` | 169 ไฟล์ — หลักสูตร, ShopLab, Playwright/Robot, Postman, k6, CI, Dockerfile, โฟลเดอร์ 1–4 + `CLAUDE.md` · ไม่มี node_modules / .venv / ฐานข้อมูล / ผลรัน (ตรวจรายการ staged ก่อน commit) |
| 3 | Identity | ตั้งเฉพาะ commit นี้ด้วย `-c user.name/user.email` (ไม่แก้ git config ของเครื่อง) · message ลงท้ายด้วย Co-Authored-By ตามกติกา |
| 4 | สิ่งที่ไม่ได้ทำ | ไม่ push (ยังไม่มี remote) · ไม่ตั้ง `.gitattributes` — Git เตือน LF→CRLF ตอน checkout บน Windows แต่ blob ใน repo เป็น LF |

---

## 2026-11-10 — CL-005 · สร้างไฟล์โจทย์ที่แล็บอ้างถึง (Backlog P1 #5)

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `tests/playwright/tests/exercises/flaky.spec.ts` + `flaky.solution.spec.ts` | ไม่มี (M17 Lab 17.2 บอกว่า "instructor ให้ไฟล์") | โจทย์ 6 tests + เฉลย; project `exercises` แบบ opt-in (`EXERCISES=1`) | ผู้เรียนทำแล็บไม่ได้ถ้าไม่มีไฟล์ | REF-086 |
| 2 | `tests/playwright/tests/exercises/bad-checkout.spec.ts` | ไม่มี (M15 Lab 15.4) | test เขียว 3 ตัวที่มี smell ครบ 8 แบบ | โจทย์ refactor ต้องเริ่มจากของที่ผ่านอยู่ | – |
| 3 | `tests/robot/data/pricing.csv` + `tests/robot/solutions/06_pricing_datadriver.robot` | ไม่มี (M12 Lab 12.2) | CSV 11 แถว + เฉลย; `requirements.txt` เพิ่มบรรทัด optional | แล็บ DataDriver ต้องมีข้อมูลและเฉลยที่ยืนยันแล้ว | REF-087 |
| 4 | `docs/instructor/exercise-keys.md` | ไม่มี | เฉลย + ผลวัดจริงของทั้ง 3 แล็บ | ผู้สอนต้องมี answer key | – |
| 5 | M12 Lab 12.2, M15 Lab 15.4, M17 Lab 17.2 | ประโยคเดียว "instructor ให้…" | ระบุไฟล์ คำสั่งรัน เป้าหมาย เกณฑ์ผ่าน | ให้ผู้เรียนเริ่มได้เอง | REF-086, REF-087 |
| 6 | `playwright.config.ts`, `package.json` | – | project `exercises` (opt-in) + scripts `test:exercises:*` | ไม่ให้โจทย์ที่ตั้งใจพังปนกับชุดทดสอบปกติ — ยืนยันแล้ว `--list` ยังเป็น 110 tests | – |

**ผลที่ยืนยันด้วยการรันจริง:**
- `flaky.spec.ts` ×20 (8 workers): test 1 = 14/20, 2 = 15/20, 3 = 1/20, 4 = 0/20, 5 = 0/20, 6 = 10/20 · `flaky.solution.spec.ts` ×20 = **120/120 ผ่าน**
- `bad-checkout.spec.ts`: เขียว 3/3 (รัน 4 ครั้ง ~28–29 วินาที) · `tsc --noEmit` ผ่าน
- `06_pricing_datadriver.robot`: ปกติ 11/11 ผ่าน · Bug Mode fail 5/11 (R2, R4, R5, R6, R9)

**ข้อผิดพลาดของตัวเองที่แก้ระหว่างทาง:** (1) test 5 เดิม (hover menu overlay) ผ่าน 20/20 เพราะแอปถูกแก้ไปแล้ว ไม่ใช่โจทย์จริง → เปลี่ยนเป็น modal ที่เปิดค้าง; ลองอีกแบบ (context menu บังปุ่มข้างๆ) ก็ผ่านเช่นกัน จึงไม่ใช้ (2) สร้างไฟล์ log หลุดนอกโฟลเดอร์โปรเจกต์ครั้งหนึ่ง ลบแล้ว

**ข้อจำกัด:** test 4–5 fail ทุกรอบ (ไม่ได้ intermittent จริง) — ระบุไว้ใน exercise-keys แล้ว

---

## 2026-11-10 — CL-004 · ตรวจ Dockerfile ของ ShopLab (ไม่มีเนื้อหาหลักสูตรเปลี่ยน)

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | `practice-app/.dockerignore` | ไม่มี | ตัด `node_modules`, `data`, `test`, Dockerfile ออกจาก build context | ไม่มีไฟล์นี้ `docker build` จะส่ง node_modules และฐานข้อมูล SQLite ทั้งก้อนเข้า context | – |
| 2 | `practice-app/Dockerfile` | ไม่มี comment เรื่อง test hooks | เพิ่ม comment: hooks เปิดโดยตั้งใจ ตั้ง `NODE_ENV=production` เพื่อปิด | ผู้ใช้ image ควรรู้ว่า `/api/test/*` เปิดอยู่ (REQ-SEC-05) | – |

**ผลการตรวจ:** Docker/Podman/WSL ไม่ได้ติดตั้งในเครื่อง จึง **ยังไม่ได้ build image จริง** · replay ขั้นตอนใน Dockerfile แบบ native ผ่าน: `npm ci --omit=dev` จากไฟล์ที่ COPY เท่านั้น → รันด้วย env ของ image → `/api/health` 200, หน้า `/` และ `/lab` 200, `BUG_MODE=1` เปิด bug mode ได้ · `NODE_ENV=production` → `/api/test/reset` ตอบ 404 ตามที่ comment ระบุ

---

## 2026-11-10 — CL-003 · Fact-check รอบที่ 1 (คิว 103 claims → todo 0)

**ผลรวม:** verified 22 · corrected 10 จุดใน claim + 6 จุดที่ตรวจเพิ่มนอกคิว · internal 10 · skip 61 (ไม่ใช่ข้อเท็จจริง: การออกแบบหลักสูตร, roadmap, คำสั่งแล็บ, คำถาม quiz)
**เครื่องมือ:** `extract_claims.py` → `apply_verdicts.py` (ใหม่) → `compare_versions.py` → `run_all.py` · verdicts อยู่ใน `fact-check-verdicts.csv`

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | M01 หลักการข้อ 3 | "หาบั๊กตอน requirement ถูกกว่าตอน production หลายสิบเท่า" | "หาบั๊กยิ่งเร็ว ยิ่งแก้ง่ายและถูกกว่า (ISTQB ไม่ได้ให้ตัวเลข — ตัวเลข 10–100 เท่า ที่อ้างกันบ่อยมีหลักฐานอ่อน)" | หลักการใน syllabus ไม่มีตัวเลขคูณ; หลักฐานของ cost curve ถูกวิจารณ์ว่าอ่อน | REF-001, REF-066 |
| 2 | M02 §6 Pairwise | "งานวิจัยพบว่าบั๊กส่วนใหญ่เกิดจาก interaction ของ 2 ปัจจัย" | "NIST (Kuhn et al. 2004): failure ส่วนใหญ่เกิดจากปัจจัยเดียวหรือสองปัจจัย (> 70% ในข้อมูลอุปกรณ์การแพทย์) ไม่พบเกิน 6 … ขั้นต่ำ 3 × 4 = 12" | ข้อความเดิมคลาดเคลื่อน (ละ "ปัจจัยเดียว") และไม่ระบุแหล่ง | REF-060, REF-067 |
| 3 | M02 Real-world notes | "(เร็วกว่า 100 เท่า)" | "(เร็วกว่ามาก — ดูเวลาต่อ test ในตาราง pyramid ของ M04)" | ตัวเลขคูณไม่มีการวัดรองรับ | – |
| 4 | M04 §3 Test pyramid | (ไม่มีหมายเหตุ) | เพิ่มหมายเหตุ: สัดส่วน % เป็นแนวทางคร่าวๆ; Cohn/Fowler ไม่ได้กำหนดตัวเลข | ป้องกันผู้เรียนเข้าใจว่า 60–70% เป็นมาตรฐาน | REF-045, REF-063 |
| 5 | M04 §5 DORA | 4 metrics รวม "time to restore" | 5 metrics 2 กลุ่ม (Throughput / Instability) + ชื่อใหม่ failed deployment recovery time + rework rate | DORA ปรับโมเดลแล้ว | REF-068, REF-046 |
| 6 | M05 §5 gTAA | อธิบายเป็น 4 "ชั้น" | เพิ่มหมายเหตุ: CTAL-TAE v2.0 เรียก capabilities, Test Generation ไม่บังคับ, มี 4 interfaces | ให้ตรง syllabus ฉบับปัจจุบัน | REF-002 |
| 7 | M07 §3 + locator cheat sheet | "open root → เจาะเข้าได้อัตโนมัติ" | เพิ่ม "(ยกเว้น XPath)" | docs ระบุว่า XPath ไม่เจาะ shadow root | REF-071 |
| 8 | M09 §4 + เฉลยข้อ 2 | "attached · visible · stable · enabled · รับ event ได้" | "visible · stable · receives events · enabled · not inert" + ตัวอย่าง fill() | รายการทางการไม่มี "attached" แยก และมี "not inert"; แต่ละ action ตรวจต่างกัน | REF-070 |
| 9 | M13 §1 | "เร็วกว่า UI 10–100 เท่า" | "เร็วกว่า UI มาก (ไม่ต้องเปิด browser และ render หน้า)" | ตัวเลขไม่มีการวัด | – |
| 10 | M13 §7 ตาราง OWASP API | หมวดตามชื่อฉบับ 2019 (Excessive data exposure, Mass assignment, Injection แยกแถว) | หมวดตามฉบับ 2023: API1, API2, API3 (รวม 2 หมวดเดิม), API4, API5 + หมายเหตุว่า Injection ไม่อยู่ใน API 2023 | ใช้ชื่อหมวดฉบับปัจจุบัน | REF-006 |
| 11 | M16 §1 ตาราง | "เร็วกว่า UI 50 เท่า" | "เร็วกว่าคลิกผ่าน UI มาก" | ตัวเลขไม่มีการวัด | – |
| 12 | M19 §2 a11y | "อัตโนมัติ (จับได้ ~30–50%)" | "Deque 2021: ~57% ของจำนวนปัญหา (ข้อมูลผู้ผลิต); นับตาม success criteria ต่ำกว่า (20–30%)" + ปรับเฉลยข้อ 2 | ตัวเลขเดิมไม่มีแหล่ง | REF-069 |
| 13 | M19 §4 ตาราง OWASP Top 10 | รหัสฉบับ 2021 (A02 Crypto, A03 Injection, A04 Insecure Design, A05 Misconfig, A07 Identification & Auth) | รหัสฉบับ 2025 (A02 Misconfig, A04 Crypto, A05 Injection, A06 Insecure Design, A07 Authentication Failures) + เพิ่มแถว A10 Mishandling of Exceptional Conditions + ปรับเฉลยข้อ 4 | OWASP Top 10:2025 ออกแล้ว | REF-076 |
| 14 | 01-course-overview ตาราง certification | "ISTQB Agile Tester / Test Automation Strategy" แถวเดียว · "Playwright (ไม่มีใบรับรองทางการ)" | แยก CTFL-AT และ CT-TAS (Specialist ต้องมี CTFL) · RFCP ระบุผู้ออก · Playwright "ไม่พบใบรับรองทางการจาก Microsoft/ทีม Playwright (มีของรายอื่น)" | ชื่อและเงื่อนไขใบรับรองให้ถูกต้อง | REF-077, REF-079 |
| 15 | 00-project-plan ตาราง priority | "งานจริงในบริษัท > 50% เป็น API/Integration" | "งานจริงจำนวนมากเป็น API/Integration และ business rule ทดสอบที่ API ได้เร็วและเสถียรกว่า" | ตัวเลขไม่มีแหล่ง | – |
| 16 | M20 §5 Test maturity | "อ้างอิงโมเดล: TMMi, TPI NEXT" | ระบุว่าเป็นฉบับย่อของหลักสูตร ชื่อระดับตาม TMMi (staged) และ TPI NEXT เป็นแบบ continuous | ไม่ให้เข้าใจว่าเป็นนิยามทางการของ TMMi | REF-082, REF-083 |
| 17 | M21 §4 | "Applitools แยกการเปลี่ยนที่มีความหมายกับ noise ได้ดีกว่า pixel diff" | "ผู้ผลิตระบุว่า … ยังไม่พบ benchmark อิสระ ควรทดลองกับหน้าจริง" | เป็นคำกล่าวอ้างของผู้ผลิต | REF-084 |
| 18 | M22 บรรทัด 5 | "เทียบเท่า "Practical Skills Exam" ของ CCNA" | "เทียบได้กับการสอบภาคปฏิบัติ (skills exam) ในหลักสูตร CCNA" | ยังไม่ได้ยืนยันชื่อการสอบที่แน่นอน | – |

**ยืนยันแล้ว ไม่ต้องแก้:** CTFL บทที่ 1/4/5 (M01–M03), CTAL-TAE บทที่ 1–2 และ 3 (M05, M15), 7 principles, Testing Trophy, ที่มาของ quadrants, Node ≥ 22.13, RF 7 VAR, RF 4 `--skiponfailure`, ZAP baseline, WebDriver W3C, Playwright test agents, RFCP

**Verification (ขั้นที่ 3):** `compare_versions.py` กับ backup ทั้ง 15 ไฟล์ — similarity 92–99.9%, ไม่มีหัวข้อหาย, ลำดับ section ไม่เปลี่ยน (เปลี่ยนชื่อหัวข้อ M13 §7 โดยตั้งใจ) · `run_all.py` ผ่านทั้ง 4 ตรวจ

**ข้อจำกัด:** `extract_claims.py` จับเฉพาะประโยคที่มีตัวเลข/ชื่อมาตรฐาน/ชื่อเครื่องมือ — ข้อเท็จจริงที่เขียนเป็นข้อความธรรมดาอาจหลุดคิว (เช่น ตาราง 7 principles ถูกตรวจเพิ่มด้วยมือ) · แหล่งที่ระบุ "via search summary" ยังไม่ได้เปิดอ่านต้นฉบับเต็ม

---

## 2026-11-10 — CL-002 · ตั้งระบบ workflow 4 ขั้นตอน + baseline audit

| # | จุดที่แก้ | เดิม | ใหม่ | เหตุผล | อ้างอิง |
|---|---|---|---|---|---|
| 1 | โครงสร้างโปรเจกต์ | ไม่มี | `1. memory folder`, `2. reference folder`, `3. asset folder`, `4. script folder` | ผู้ใช้กำหนดโครงสร้างการจัดเก็บและ workflow | – |
| 2 | `CLAUDE.md` (ใหม่) | ไม่มี | กติกา workflow 4 ขั้น + รูปแบบการตอบ + ห้ามใช้ โปรเจกต์ต้นทาง | ให้ทุก session ทำตามโดยอัตโนมัติ | – |
| 3 | `4. script folder/` | ไม่มี | `audit_structure.py`, `text_lint.py`, `extract_claims.py`, `check_links.py`, `compare_versions.py`, `run_all.py`, prompt templates | เครื่องมือสำหรับขั้นที่ 1–3 | – |
| 4 | `text_lint.py` | ตรวจคำไทยซ้ำแบบ regex ตรงๆ → false positive 3 จุด | เพิ่ม allowlist จาก `3. asset folder/lint-allowlist.txt` และตรวจขอบคำของ term ทั้งหน้าและหลัง | ภาษาไทยไม่มีเว้นวรรค ขอบคำที่ถูกต้องดูเหมือนคำซ้ำ: "ยกตัวอย่าง\|อย่างละ" (M03:115), "ทำไม\|ทำไม่ได้" (M07:123), "เป้าหมาย\|ตายตัว" (M20:37) — ตรวจด้วยตาแล้วถูกต้องทั้งหมด | – |
| 5 | `docs/modules/M22-capstone-and-career.md` บรรทัด 2 | (ไม่มีบรรทัดนี้) | `<!-- audit-exempt: lab, quiz, answers (capstone module …) -->` | M22 ตั้งใจไม่มี lab/quiz ท้ายบท เพราะ capstone + final exam แทน; ทำเครื่องหมายให้ audit รู้ แทนการแก้เนื้อหา | – |
| 6 | `2. reference folder/references.md` | ไม่มี | ดัชนีแหล่งอ้างอิง 31 รายการ (REF-001…065) สถานะ `candidate` | รวมแหล่งที่หลักสูตรอ้างแนวคิดมา เพื่อใช้ fact-check ต่อ — **ยังไม่ได้เปิดอ่านยืนยัน** | REF-001…065 |
| 7 | `3. asset folder/glossary.md`, `quotes.md` | ไม่มี | ศัพท์ 33 คำ (มีคอลัมน์ canonical spelling ให้ lint ใช้), quote 2 รายการ สถานะ candidate | คลังคำศัพท์และวัตถุดิบกลาง | REF-040 |
| 8 | `1. memory folder/fact-check-queue.csv` | ไม่มี | 105 claims จากเอกสารทั้งหมด สถานะ `todo` | คิวงาน fact-check ขั้นที่ 1 | – |

**ผล baseline (หลังแก้):** structure 22/22 OK · broken links 0 · text lint 0 · fact-check queue 105 todo
**เนื้อหาหลักสูตร:** ไม่มีการเปลี่ยนข้อความสอน (มีเพียง comment ใน M22)

---

## 2026-11-10 — CL-001 · สร้างหลักสูตร v1.0
สร้าง plan, overview, 22 modules, templates, cheat sheets, ShopLab, reference frameworks (Playwright/Robot), Postman, k6, CI, Dockerfile.
แก้ระหว่างทาง (จากผลการรันจริง): header ShopLab ลบ `aria-label` ที่ไม่ตรงข้อความ (axe `label-content-name-mismatch`), เมนู hover blur หลังคลิก, แยก project `ui-admin`, Robot `browser.resource`, Newman `disableCookies`, visual project แบบ opt-in, tsconfig สำหรับ TypeScript 7

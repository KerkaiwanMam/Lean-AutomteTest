# Robot Framework Assignments — งานที่ให้คะแนน (ใช้คู่กับ Workbook)

> 5 งาน + Capstone · ทำหลังจบระดับที่กำหนดใน [workbook.md](workbook.md) · แต่ละงานเป็นโจทย์แบบงานจริง: มีบริบท ข้อกำหนดขั้นต่ำ สิ่งที่ต้องส่ง และเกณฑ์ให้คะแนน 100 คะแนน

## กติการ่วมของทุกงาน

- ส่งเป็นโฟลเดอร์ `submissions/<ชื่อ>/<รหัสงาน>/` (หรือ branch/PR ตามที่ผู้สอนกำหนด) ที่มี suite, resource, ข้อมูล, `README.md` บอกวิธีรัน และผลการรันล่าสุด (`report.html`, `log.html`)
- ทดสอบเฉพาะ ShopLab และ LoanLab ใน `practice-app/` · ห้ามแก้โค้ดของ practice app
- **ไม่ผ่านทันที (0 คะแนนทั้งงาน)** ถ้ามีรหัสผ่านหรือ token อยู่ในไฟล์ที่ส่ง หรือ baseline ของ grader ไม่เขียว (suite ไม่ผ่านกับระบบที่ไม่มีบั๊ก)
- **Grader** วัดว่า suite จับบั๊กที่ฝังไว้ได้จริงกี่ตัว: ผู้สอนรัน `tools/grade_suite.py` โดยเปิดบั๊กทีละตัวที่ผู้เรียน **ไม่รู้รายชื่อล่วงหน้า** — เขียน test จาก requirement ไม่ใช่จากรายการบั๊ก (วิธีรันอยู่ใน [docs/assessments/README.md](../../assessments/README.md))
- ใช้ AI assistant ได้ แต่ต้องอธิบายทุกบรรทัดที่ส่งได้ตอนผู้สอนถาม

---

## A1 — API smoke suite ของ ShopLab (หลังระดับ 2 · ⏱ 4 ชม.)

**บริบท:** ทีมต้องการ suite สั้นที่รันทุก push เพื่อบอกว่า API หลักของร้านยังใช้ได้ ใช้เวลาไม่เกิน 2 นาที

**ขั้นต่ำ**
- API ด้วย RequestsLibrary: login (สำเร็จ, รหัสผิด, ผู้ใช้ไม่มีอยู่), ค้นหาสินค้า, เรียง, แบ่งหน้า, ตะกร้า (เพิ่ม, จำนวนเกินกำหนด), quote
- keyword ของตัวเองใน resource แยก · ตัวแปรและ timeout มีชื่อและเหตุผล · test ทุกตัวสร้างผู้ใช้ของตัวเอง
- tag: `smoke`, `api`, และ `REQ-xxx` ทุก test · มี test อย่างน้อย 1 ตัวที่ SKIP พร้อมเหตุผลเมื่อรันกับ environment ที่ไม่รองรับ

**ส่ง:** suite + resource + README + ตารางผลของคำสั่ง `--include` / `--exclude` / `--skip` 3 แบบพร้อม return code

| เกณฑ์ | คะแนน |
|---|---|
| Grader: บั๊กในขอบเขตงานนี้ 5 ตัว ตัวละ 10 | 50 |
| ออกแบบ keyword, ตัวแปร, setup/teardown ตามบท 04–07 | 20 |
| ความเป็นอิสระของ test (`--randomize tests` 3 รอบเขียว, `-t` ทีละตัวเขียว) | 15 |
| ข้อความ fail อ่านแล้วรู้ว่า requirement ใดผิด | 15 |

ผู้สอน: `python tools/grade_suite.py --cwd <ที่ส่ง> --cmd "robot --outputdir {out} ." --bugs BUG-03,BUG-04,BUG-05,BUG-10,BUG-13`

---

## A2 — UI suite แบบแยกชั้นด้วย SeleniumLibrary (หลังระดับ 3 · ⏱ 6 ชม.)

**บริบท:** ทีมมี UI test แบบไฟล์เดียวที่พังทุกครั้งที่หน้าจอเปลี่ยน งานนี้คือวางโครงที่เพิ่มหน้าจอใหม่ได้โดยไม่ต้องแก้ของเดิม

**ขั้นต่ำ**
- หน้า login (สำเร็จ, รหัสผิด, บัญชีถูก lock), ค้นหาสินค้า (คำเล็ก/ใหญ่, ภาษาไทย), ใส่ตะกร้าแล้ว badge นับถูก, ค่าส่งฟรีที่ขอบ 1,000 บาทในหน้าตะกร้า
- โครง `locators/ core/ pages/ flows/ tests/` · ไฟล์รวม import ไม่มี keyword ของตัวเอง · SeleniumLibrary import ที่เดียว
- ไม่มี `Sleep` ในชั้น pages/flows/tests · implicit wait = 0
- test ที่ไม่ได้ทดสอบหน้า login ให้ login ผ่าน API + cookie

**ส่ง:** suite + README ที่มีแผนภาพชั้นและ "เพิ่มหน้าจอใหม่ต้องแตะไฟล์อะไรบ้าง" + ผลการรัน 5 รอบติด

| เกณฑ์ | คะแนน |
|---|---|
| Grader: บั๊กในขอบเขต 4 ตัว ตัวละ 10 | 40 |
| สถาปัตยกรรมตามบท 08 (ตรวจด้วยการให้ผู้เรียนเพิ่มหน้าจอใหม่ 1 หน้าต่อหน้าผู้สอน) | 25 |
| Locator ตามบท 09 และการรอตามบท 11 | 20 |
| เสถียร 5 รอบติด | 15 |

ผู้สอน: `--bugs BUG-01,BUG-03,BUG-11,BUG-13` (BUG-01 ต้องเห็นจากหน้าตะกร้า ไม่ใช่จาก API)

---

## A3 — LoanLab: decision table, สิทธิ์ และฐานข้อมูล (หลังระดับ 4 · ⏱ 8 ชม.)

**บริบท:** ทีมสินเชื่อจะแก้กฎการชำระและการกลับรายการ ต้องการ regression ที่ BA เพิ่มแถวข้อมูลเองได้ และพิสูจน์ผลถึงระดับฐานข้อมูล

**ขั้นต่ำ**
- decision table การชำระ (R1–R6 ทุกค่าขอบใน REQUIREMENTS-LOANLAB.md §3) จาก CSV · ตรวจ CSV ใน Suite Setup และรายงานทุกปัญหา · เลือกแถวจากบรรทัดคำสั่งได้
- reversal: บางส่วน, ทั้งหมด, ซ้ำ, ลูกค้าทำเอง · สิทธิ์: ลูกค้าคนอื่นอ่านข้อมูลไม่ได้
- ฐานข้อมูลแบบ read-only: แถวของรายการ, รายการที่ถูกปฏิเสธไม่ทิ้งแถว, ledger = outstanding
- oracle ใน Python สำหรับยอดขั้นต่ำ (ระดับ 6.1 ทำล่วงหน้าได้)

**ส่ง:** suite + CSV + library + README ที่อธิบายว่า BA เพิ่มแถวอย่างไร

| เกณฑ์ | คะแนน |
|---|---|
| Grader: บั๊ก LoanLab 10 ตัว ตัวละ 5 | 50 |
| Data-driven ตามบท 10 (ตรวจข้อมูล, SKIP พร้อมเหตุผล, เลือกแถวได้) | 20 |
| ฐานข้อมูล read-only และ query ที่ไม่ใช้ตรรกะเดียวกับแอป | 15 |
| ทดสอบสิทธิ์ด้วยผู้ใช้สองคน | 15 |

ผู้สอน: `--bugs LL-BUG-01,LL-BUG-02,LL-BUG-03,LL-BUG-04,LL-BUG-05,LL-BUG-06,LL-BUG-07,LL-BUG-08,LL-BUG-09,LL-BUG-13` · ชุดอ้างอิงของผู้สอนจับได้ 10/10 (ตรวจเมื่อ 2026-11-29) · test ฐานข้อมูลอ่านไฟล์ `practice-app/data/shoplab.db` ตรงๆ ขณะที่ grader รันแอปกับ data folder ชั่วคราว จึงให้คะแนนส่วนฐานข้อมูลจากการรันปกติ ไม่ใช่จาก grader

---

## A4 — ทำให้เสถียรและส่งหลักฐานได้ (หลังระดับ 5 · ⏱ 5 ชม.)

**บริบท:** ผู้จัดการขอ "หลักฐานการทดสอบ" ที่ส่งให้ทีมธุรกิจได้ และ suite ที่ไม่แดงเองตอนกลางคืน

**ขั้นต่ำ**
- เริ่มจาก `exercises/L5_flaky.robot`: ตาราง สาเหตุ → วิธีแก้ ของทุก test แล้วแก้
- evidence pack: ภาพหลักฐานต่อเคส (รวมกรณีไม่มีข้อมูล) ในโฟลเดอร์ของเคส แยกจากภาพ debug · ข้อความ fail ทุกตัวมีครบ 3 ส่วน (อะไรพัง · หลักฐาน · ไปเช็กอะไรต่อ)
- pre-commit gate ที่จับชื่อ keyword ผิดใน TRY/EXCEPT ได้

**ส่ง:** suite + ตารางสาเหตุ + evidence pack 1 ชุด + ผล `--randomize tests` 5 รอบ

| เกณฑ์ | คะแนน |
|---|---|
| หาสาเหตุถูกทุก test และวิธีแก้ไม่ใช่การเพิ่ม retry/Sleep | 35 |
| เสถียร (`--randomize tests` 5 รอบ, `-t` ทีละตัว) | 20 |
| Evidence pack ส่งให้คนนอกทีมได้ | 25 |
| Gate จับ `exercises/L5_dryrun_hole.robot` ได้ | 20 |

---

## A5 — Framework engineering (หลังระดับ 6–7 · ⏱ 10 ชม.)

**บริบท:** คุณเป็นคนแรกในทีมที่ต้องทำให้ทุกคนรัน suite แบบเดียวกัน ทั้งบนเครื่องตัวเองและใน CI

**ขั้นต่ำ**
- Python library อย่างน้อย 1 ตัวที่มี type hint และ Libdoc · listener ที่เขียนสรุปผลเป็น CSV
- argument file 2 โปรไฟล์ (smoke, nightly) · pre-run modifier ที่เลือก test ตาม requirement
- สคริปต์แยก PASSED / FAILED / BROKEN จาก return code
- Robocop config ของทีมพร้อมเหตุผล · pre-commit hook · CI job ที่ไม่มีความลับใน YAML และเก็บผลแม้แดง
- code review ของ `exercises/L7_review_me.robot`

**ส่ง:** โครงที่ทีมใช้ได้ทันที + README "วันแรกของคนใหม่" + สาธิต 10 นาที: เปลี่ยน option ผิด → CI รายงาน BROKEN, ใส่บั๊ก → CI รายงาน FAILED

| เกณฑ์ | คะแนน |
|---|---|
| Library + listener ใช้ได้กับ suite อื่นโดยไม่แก้ | 25 |
| Run management (argument file, modifier, rerun/merge) | 20 |
| ด่านคุณภาพ (Robocop, pre-commit, keyword checker) | 20 |
| CI (secret, แยกผล, เก็บ artifact) | 20 |
| Code review ครบและถูกต้อง | 15 |

---

## Capstone — test framework ของ LoanLab ด้วย Robot Framework (ระดับโปร · ⏱ 20 ชม.)

**บริบท:** ส่งมอบ framework ที่ทีม QA ของระบบสินเชื่อจะใช้ต่อ ครอบคลุมทั้งหน้าจอ API ฐานข้อมูล และงานสิ้นวัน

**ขั้นต่ำ**
- UI ด้วย SeleniumLibrary แบบแยกชั้น: ลูกค้าชำระ (บางส่วน/ทั้งหมด/ต่ำกว่าขั้นต่ำ), ประวัติรายการ, หน้า Back Office ของเจ้าหน้าที่
- API + ฐานข้อมูล: decision table, reversal, สิทธิ์, reconciliation
- Batch (EOD): settlement T+1 วันศุกร์ → จันทร์, รายการที่ reverse ครบไม่ถูก settle, reconciliation break, reverse หลัง EOD ไม่ได้ — test ที่เปลี่ยน business date ต้องรันแบบอนุกรม (เหตุผลอยู่ใน `tests/robot/tests/loanlab/loanlab_acceptance.robot` และ M01b §13.4)
- ระดับ 6–7 ครบ: library, listener, โปรไฟล์การรัน, ด่านคุณภาพ, CI
- เอกสาร: แผนภาพชั้น, วิธีเพิ่มหน้าจอใหม่, วิธีเพิ่มแถวข้อมูล, ความเสี่ยงที่ยังไม่ได้ทดสอบ

| เกณฑ์ | คะแนน |
|---|---|
| Grader: บั๊ก LoanLab 13 ตัว (`--bugs loanlab`) · ผ่านเมื่อจับได้ ≥ 10 ตัว เท่ากับเกณฑ์ capstone ของคอร์ส | 40 |
| สถาปัตยกรรมและการดูแลรักษา (review โดยผู้สอน + เพิ่มหน้าจอสดๆ) | 20 |
| Batch/EOD และ test isolation | 15 |
| ด่านคุณภาพและ CI | 15 |
| นำเสนอ 15 นาที: ความเสี่ยงที่เหลือและสิ่งที่จะทำต่อ | 10 |

ผู้สอน: `python tools/grade_suite.py --cwd <ที่ส่ง> --cmd "robot --outputdir {out} ." --bugs loanlab`

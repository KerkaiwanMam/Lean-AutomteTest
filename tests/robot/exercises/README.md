# ✍️ Robot Framework — ไฟล์เริ่มต้นของแบบฝึก (starter)

ไฟล์ในโฟลเดอร์นี้ **ตั้งใจให้ผิดหรือไม่เสร็จ** — ผู้เรียนแก้ตามโจทย์ใน [docs/exercises/robot/workbook.md](../../../docs/exercises/robot/workbook.md)
ไม่ถูกรวมใน `robot tests` ปกติและ CI เพราะอยู่นอกโฟลเดอร์ `tests/`

| ไฟล์ | แบบฝึก | สิ่งที่ต้องทำ |
|---|---|---|
| `L1_broken_syntax.robot` | 1.1 | แก้ไวยากรณ์ที่พัง 5 จุด |
| `L3_flat_ui.robot` | 3.4 | แยกชั้น locators / core / pages / flows / tests |
| `L5_flaky.robot` | 5.1 | หาสาเหตุ flaky ของ 5 test แล้วแก้ |
| `L5_dryrun_hole.robot` | 5.4, 7.2 | หาชื่อ keyword ผิดที่ `--dryrun` มองไม่เห็น |
| `L7_review_me.robot` | 7.4 | **ห้ามรัน** ให้ review |
| `L8_parallel/split/` | 8.1 | วัดเวลา robot กับ pabot แบบแบ่งตาม suite และตาม test |
| `L8_parallel/shared/` | 8.2 | ไฟล์ counter ที่หลาย process เขียนพร้อมกัน — ทำให้ได้ 15 ทุกรอบ |
| `L8_parallel/accounts/` | 8.3 | ทุก test ใช้บัญชีเดียวกัน — แจกบัญชีด้วย value set |
| `L8_parallel/once/`, `L8_parallel/order/` | 8.4 | setup ที่รันซ้ำทุก process · suite ที่ต้องรอกัน |
| `L8_parallel/libs/counter.py` | 8.1–8.4 | ตัวช่วยจำลองทรัพยากรที่ใช้ร่วม (ไม่ต้องแก้) |
| `L8_automate/candidates.csv` | 8.7 | ข้อมูลสมมติ 6 เคสสำหรับตัดสินว่าจะ automate อะไร |

ระดับ 8 ต้องรันด้วย pabot ใน venv ที่ activate แล้ว และลบ `results/l8-state/` ก่อนทุกรอบ

เฉลย ⚠️ spoiler อยู่ที่ [`../solutions/workbook/`](../solutions/workbook/README.md) — ลองทำเองก่อน
งานของตัวเองให้เก็บใน `tests/robot/my-work/` (สร้างเอง)

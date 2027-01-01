# ✍️ Robot Framework — ไฟล์เริ่มต้นของแบบฝึก (starter)

ไฟล์ในโฟลเดอร์นี้ **ตั้งใจให้ผิดหรือไม่เสร็จ** — ผู้เรียนแก้ตามโจทย์ใน [docs/exercises/robot/workbook.md](../../../docs/exercises/robot/workbook.md)
ไม่ถูกรวมใน `robot tests` ปกติและ CI เพราะอยู่นอกโฟลเดอร์ `tests/`

| ไฟล์ | แบบฝึก | สิ่งที่ต้องทำ |
|---|---|---|
| `M12_error_handling/` | Lab 12.5 (M12) | ทายผลของ 10 test ก่อนรัน แล้วแก้ตัวที่ผ่านโดยไม่ได้พิสูจน์อะไร — ตั้งใจให้ล้ม |
| `L1_broken_syntax.robot` | 1.1 | แก้ไวยากรณ์ที่พัง 5 จุด |
| `L3_flat_ui.robot` | 3.4 | แยกชั้น locators / core / pages / flows / tests |
| `L3_waits/sel_waits.robot`, `L3_waits/pw_waits.robot` | 3.5 | ทายผลก่อนรัน แล้วอธิบายว่าทำไมการรอแต่ละแบบผ่านหรือพัง (ตั้งใจให้พังบางเคส) |
| `L3_pom/flat_login.robot` | 3.6 | เขียน 4 test เดิมเป็นคลาส Python และแบบแยกชั้น แล้ววัดเปรียบเทียบ |
| `L3_xpath/` | 3.7 | แก้ `xpath_locators.resource` ไฟล์เดียวให้ทุก locator เจอ 1 ตัวและถูกตัว (การ์ด 16 ของ `/lab`) — ห้ามแก้ test และ `xpath_page.resource` |
| `L3_new_screen/L3_04_loanlab_history.robot` | 3.8 | คัดลอกเข้าเฟรมเวิร์กของตัวเอง กรอกใบรับหน้าจอ แล้วสร้าง locators + pages ของหน้า Payment History โดยไม่แตะ core (รันจาก `tests/robot`) |
| `L5_flaky.robot` | 5.1 | หาสาเหตุ flaky ของ 5 test แล้วแก้ |
| `L5_dryrun_hole.robot` | 5.4, 7.2 | หาชื่อ keyword ผิดที่ `--dryrun` มองไม่เห็น |
| `L5_syntax_traps.robot` | 5.5 | กับดักไวยากรณ์ของ Robot 6 test — อ่าน error แล้วหาต้นเหตุก่อนแก้ |
| `L5_field_traps.robot` | 5.6 | กับดักจากหน้างาน 5 ข้อบนการ์ด 17 ของ `/lab` — แก้เฉพาะ keyword ห้ามแก้ test |
| `L6_csv_logic/` | 6.6 | ย้ายตรรกะใน `order_cases_keywords.resource` เป็น Python library — **ห้ามแก้ไฟล์ของเดิม** เพราะเป็นตัวเทียบของ parity |
| `L7_review_me.robot` | 7.4 | **ห้ามรัน** ให้ review |
| `L8_parallel/split/` | 8.1 | วัดเวลา robot กับ pabot แบบแบ่งตาม suite และตาม test |
| `L8_parallel/shared/` | 8.2 | ไฟล์ counter ที่หลาย process เขียนพร้อมกัน — ทำให้ได้ 15 ทุกรอบ |
| `L8_parallel/accounts/` | 8.3 | ทุก test ใช้บัญชีเดียวกัน — แจกบัญชีด้วย value set |
| `L8_parallel/once/`, `L8_parallel/order/` | 8.4 | setup ที่รันซ้ำทุก process · suite ที่ต้องรอกัน |
| `L8_parallel/libs/counter.py` | 8.1–8.4 | ตัวช่วยจำลองทรัพยากรที่ใช้ร่วม (ไม่ต้องแก้) |
| `L8_automate/candidates.csv` | 8.7 | ข้อมูลสมมติ 6 เคสสำหรับตัดสินว่าจะ automate อะไร |
| `L8_report/scope.csv` | 8.8 | รายการ requirement สมมติ 12 ข้อที่ "เจ้าของระบบ" ตกลงว่าต้องทดสอบ — ตัวหารของความครอบคลุม |

`pw_waits.robot` ใช้ Browser library: ถ้าติดตั้งด้วย `rfbrowser init --skip-browsers` ให้ตั้ง `BROWSER_CHANNEL=chrome` ก่อนรัน

ระดับ 8 ต้องรันด้วย pabot ใน venv ที่ activate แล้ว และลบ `results/l8-state/` ก่อนทุกรอบ

เฉลย ⚠️ spoiler อยู่ที่ [`../solutions/workbook/`](../solutions/workbook/README.md) — ลองทำเองก่อน
งานของตัวเองให้เก็บใน `tests/robot/my-work/` (สร้างเอง)

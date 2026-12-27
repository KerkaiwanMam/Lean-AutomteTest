# Robot Framework ทีละขั้น

> คู่มือลงมือทำทีละขั้น: เริ่มจากไฟล์ `.robot` ไฟล์เดียว 3 บรรทัด แล้วค่อย ๆ โตเป็นโปรเจกต์ทดสอบ ShopLab ที่แบ่งไฟล์และโฟลเดอร์แบบที่ทีมจริงใช้ ทุกขั้นบอกว่าพิมพ์อะไร รันคำสั่งอะไร ควรเห็นผลอะไร และทำไมถึงทำแบบนั้น

**ประเภท:** ภาคเสริมของ Level 3 (เรียนคู่กับ M11–M12) · **เวลา:** ~10 ชั่วโมง · **ระดับ:** เริ่มต้น (ไม่ต้องเขียนโปรแกรมเป็นมาก่อน ยกเว้นบท 08 ที่ใช้ Python นิดหน่อย) · **เครื่องมือ:** Robot Framework 7.5.1, Browser library 21.0.0 (ทดสอบกับเวอร์ชันนี้)

---

## คอร์สนี้ต่างจาก M11–M12 อย่างไร

M11 และ M12 สรุปความรู้ทั้งหมดไว้ในหน้าเดียวแบบหนังสืออ้างอิง เหมาะกับการเปิดดูซ้ำ แต่คนที่เพิ่งเริ่มมักติดตรงที่ "ต้องเริ่มพิมพ์ที่ไฟล์ไหน" และ "ไฟล์นี้ควรอยู่โฟลเดอร์ไหน"

คอร์สนี้สอนแบบกลับกัน: **ทำก่อน แล้วค่อยอธิบาย** และ **แยกไฟล์เมื่อเจอปัญหาจริง** ไม่ใช่เพราะมีคนบอกให้แยก

1. บท 01–02 เขียน test ที่ไม่ต้องเปิด browser เพื่อเข้าใจ syntax และอ่านผลการรัน
2. บท 03–04 ทดสอบหน้า login ของ ShopLab ในไฟล์เดียว จนไฟล์เริ่มยาวและซ้ำ
3. บท 05–06 แยก locator และ keyword ออกเป็น resource file แล้วจัดเป็นโฟลเดอร์
4. บท 07–08 แยกค่าตั้งตามสภาพแวดล้อม เขียน keyword ด้วย Python และทำ data-driven test
5. บท 09 สรุปว่าไฟล์แต่ละแบบควรอยู่ที่ไหน และเชื่อมไปโครง 5 ชั้นของ M12

## บทเรียน

| บท | เรื่อง | ผลลัพธ์ที่ได้ | เวลา |
|---|---|---|---|
| [01](01-first-test.md) | Test แรกและการอ่านผล | `hello.robot` ที่รันผ่าน · อ่าน console, `log.html`, `report.html`, return code | 45 นาที |
| [02](02-variables-and-keywords.md) | Variables และ keyword ของเราเอง | ตัวแปร 3 ชนิด · keyword ที่รับ argument และคืนค่า · override ค่าจาก command line | 60 นาที |
| [03](03-first-shoplab-test.md) | Test แรกบน ShopLab | login ผ่าน browser จริง · Setup/Teardown | 60 นาที |
| [04](04-more-tests-keywords-tags.md) | เพิ่ม test, ย้ายขั้นตอนเป็น keyword, ติด tag | 3 test ที่อ่านเหมือนเอกสาร · เลือกรันด้วย tag และชื่อ | 60 นาที |
| [05](05-split-into-resource-files.md) | แยกไฟล์ครั้งแรก: resource file | `resources/common.resource` + `resources/login_page.resource` | 75 นาที |
| [06](06-folders-and-init-file.md) | แยกโฟลเดอร์และ `__init__.robot` | โปรเจกต์ `tests/` + `resources/pages/` · ลำดับการรัน · ชื่อ suite | 90 นาที |
| [07](07-config-and-environments.md) | ค่าตั้งตามสภาพแวดล้อม | `variables.py` · environment variable · argument file สำหรับเครื่องตัวเองและ CI | 75 นาที |
| [08](08-python-library-and-data-driven.md) | Python library และ data-driven test | `libraries/price_tools.py` · `Test Template` | 90 นาที |
| [09](09-project-structure-guide.md) | สรุป: ไฟล์นี้ควรอยู่ที่ไหน | ตารางตัดสินใจ · ข้อห้าม · ทางไปต่อ (M12, Workbook) | 30 นาที |

## โปรเจกต์ที่คุณจะได้เมื่อจบบท 08

```
workspace/
├── .gitignore                    ← ไม่เก็บ results/ เข้า Git
├── args/
│   ├── local.args                ← ตัวเลือกตอนรันบนเครื่องตัวเอง
│   └── ci.args                   ← ตัวเลือกตอนรันบน CI
├── libraries/
│   └── price_tools.py            ← keyword ที่เขียนด้วย Python
├── resources/
│   ├── common.resource           ← import Browser ที่เดียว, เปิด browser, เปิดหน้า
│   ├── variables.py              ← URL, headless, บัญชีทดสอบ (อ่านจาก environment variable)
│   └── pages/
│       ├── login_page.resource   ← locator + keyword ของหน้า /login
│       └── catalog_page.resource ← locator + keyword ของหน้ารายการสินค้า
└── tests/
    ├── __init__.robot            ← เปิด browser ครั้งเดียวให้ทุก suite ในโฟลเดอร์
    ├── 01__login.robot
    ├── 02__catalog.robot
    └── 03__categories.robot      ← data-driven
```

## เตรียมเครื่องก่อนเริ่ม

ทำครั้งเดียว จาก root ของรีโป (โฟลเดอร์ที่มี `requirements.txt`):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
rfbrowser init --skip-browsers
```

- `rfbrowser init` ติดตั้งส่วนที่ Browser library ใช้คุยกับ Playwright ตัวเลือก `--skip-browsers` ไม่โหลด browser ของ Playwright เพราะคอร์สนี้ใช้ Google Chrome ที่ติดตั้งในเครื่องอยู่แล้ว (ดู [การเตรียมเครื่องในภาพรวมหลักสูตร](../01-course-overview.md))
- เปิด ShopLab ให้ทำงานที่ `http://localhost:3000` ก่อนเริ่มบท 03 และ reset ข้อมูลก่อนทุกบท (`npm run reset --prefix practice-app`)

สร้างโฟลเดอร์ทำงานของคุณ (Git ไม่เก็บโฟลเดอร์นี้):

```powershell
cd tests\robot-step-by-step
mkdir workspace
cd workspace
robot --version
```

ถ้าเห็น `Robot Framework 7.5.1 (Python 3.x on win32)` แปลว่าพร้อม ถ้าเห็นว่าไม่รู้จักคำสั่ง `robot` แปลว่ายังไม่ได้เปิด `.venv` (คำสั่ง `Activate.ps1` ด้านบน)

## เฉลยของแต่ละบท

ทุกบทมีโฟลเดอร์ผลลัพธ์ที่รันผ่านแล้วอยู่ที่ `tests/robot-step-by-step/stepNN/` (เช่น บท 05 → `step05/`) ใช้เทียบเมื่อติด หรือเมื่อทำเสร็จแล้วอยากดูว่าตรงกันไหม โค้ดในบทเรียนกับไฟล์ในโฟลเดอร์เหล่านี้ตรงกันทุกตัวอักษร (script `audit_structure.py --rsb` ตรวจให้)

## วิธีเรียนให้ได้ผล

- **พิมพ์เอง อย่าคัดลอกทั้งไฟล์** อย่างน้อยในบท 01–04 เพราะ error ส่วนใหญ่ของมือใหม่มาจากช่องว่าง ซึ่งจะเข้าใจก็ต่อเมื่อเจอเอง
- **รันทุกครั้งที่แก้** แล้วเทียบกับ "ผลที่ควรเห็น" ในบท ถ้าไม่ตรง ให้อ่านกล่อง "ผิดบ่อย" ก่อนเปิดเฉลย
- **เปิด `log.html` ทุกครั้งที่ fail** ไม่ใช่แค่อ่านบรรทัดสุดท้ายใน console

## ใช้คู่กับคู่มือช่าง

ท้ายทุกบทมีกล่อง **📖 อ่านต่อในคู่มือช่าง** ชี้ไปบทที่ตรงกันใน [คู่มือช่าง Robot Framework](../site/handbook/robot-framework-handbook.html) (22 บท) และ [Field Manual](../site/handbook/robot-framework-field-manual.html) (11 หัวข้อ)

| | Robot ทีละขั้น (ที่นี่) | คู่มือช่าง + Field Manual |
|---|---|---|
| แบบไหน | ลงมือสร้างโปรเจกต์เดียวไปทีละขั้น มีเฉลยรันได้ทุกขั้น | หนังสืออ้างอิงตามหัวข้อ จากงานจริง เปิดอ่านเฉพาะบทได้ |
| Library | Browser library (Playwright) | SeleniumLibrary |
| โครงโฟลเดอร์ | เริ่มจากไฟล์เดียว โตเป็น `tests/` + `resources/pages/` + `libraries/` | โครง 6 ชั้นที่ทีมใช้อยู่แล้ว |
| เรื่องที่มีแค่ฝั่งนั้น | `Fill Secret`, `variables.py` + environment variable, argument file | การรอ, flaky, XPath, Robocop, Jenkins, listener, 12 เทคนิคจากหน้างาน |

ทางที่แนะนำ: ทำบทที่นี่ให้รันผ่านก่อน แล้วค่อยอ่านบทในกล่อง ตอนนั้นจะเห็นภาพว่าคู่มือกำลังพูดถึงอะไร

> 💡 อ้างอิงหลักของคอร์สนี้คือ [Robot Framework User Guide](https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html) (REF-021) เวอร์ชัน 7.5.1 พฤติกรรมที่บอกในบทเรียนรันทดสอบจริงด้วย Robot Framework 7.5.1 บน Windows แล้ว

[เริ่มบท 01 →](01-first-test.md)

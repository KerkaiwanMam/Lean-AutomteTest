# 09 · สรุป: ไฟล์นี้ควรอยู่ที่ไหน

> ⏱ 30 นาที · รวมทุกการตัดสินใจเรื่องการแบ่งไฟล์และโฟลเดอร์ในบท 01–08 เป็นตารางเดียวที่เปิดดูได้ระหว่างทำงาน พร้อมข้อห้ามของแต่ละโฟลเดอร์ และวิธีขยายโปรเจกต์เมื่อโตขึ้นไปเป็นโครง 5 ชั้นของ M12

## เป้าหมาย

1. ตัดสินได้ว่าโค้ดที่กำลังจะเขียนควรไปไฟล์ไหน โดยใช้คำถามไม่กี่ข้อ
2. ตรวจโปรเจกต์ของตัวเองด้วย checklist ของข้อห้าม
3. รู้ว่าเมื่อไรควรแยกชั้นเพิ่ม และเมื่อไรยังไม่ควร

## โครงที่ได้จากบท 08

```
workspace/
├── args/                  ตัวเลือกการรันของแต่ละที่ (บท 07)
├── libraries/             keyword ภาษา Python ที่ไม่แตะ browser (บท 08)
├── resources/
│   ├── common.resource    import library ที่เดียว, เปิด browser, เปิดหน้า (บท 05)
│   ├── variables.py       ค่าตามสภาพแวดล้อม (บท 07)
│   └── pages/             ไฟล์ละ 1 หน้าจอ: locator + keyword (บท 05–06)
├── tests/
│   ├── __init__.robot     setup ครั้งเดียวของทั้งโฟลเดอร์ (บท 06)
│   └── NN__*.robot        test ที่อ่านเหมือนเอกสาร (บท 04, 06, 08)
├── results/               ผลการรัน ไม่เข้า Git (บท 06)
└── .gitignore
```

## ตารางตัดสินใจ: กำลังจะเขียน... → ไปไฟล์ไหน

| กำลังจะเขียน | ไปที่ | บทที่สอน |
|---|---|---|
| ชื่อ test, tag, "test นี้พิสูจน์อะไร" | `tests/NN__<เรื่อง>.robot` | 04, 06 |
| setup ที่ทุก suite ในโฟลเดอร์ต้องมี (เปิด browser, reset ข้อมูล) | `tests/__init__.robot` | 06 |
| `Library    Browser` และค่าตั้งของ library | `resources/common.resource` เท่านั้น | 05 |
| URL, headless, ชื่อบัญชีทดสอบ, ค่าที่ต่างกันระหว่างเครื่อง | `resources/variables.py` (อ่าน environment variable) | 07 |
| locator ของหน้าจอ | `resources/pages/<หน้า>_page.resource` ส่วน Variables | 05 |
| การกระทำและการตรวจบนหน้าจอเดียว (`Submit Credentials`, `Product Count Should Be`) | `resources/pages/<หน้า>_page.resource` ส่วน Keywords | 05 |
| ขั้นตอนที่ใช้แค่ในไฟล์ test เดียว | `*** Keywords ***` ของไฟล์ test นั้น (ย้ายเมื่อมีไฟล์ที่สองต้องใช้) | 06, 08 |
| การแปลงหรือคำนวณข้อมูลที่ไม่แตะ browser | `libraries/<เรื่อง>.py` | 08 |
| ข้อมูลหลายแถวที่ใช้ขั้นตอนเดียวกัน | แถวใน `Test Template` (ข้อมูลน้อย) หรือ `data/*.csv` + DataDriver (ข้อมูลมาก, M12 §3) | 08 |
| ตัวเลือกการรันที่ใช้ซ้ำ | `args/<ที่รัน>.args` | 07 |
| รหัสผ่าน, token จริง | **ไม่อยู่ในไฟล์ใดเลย** → environment variable หรือ vault | 03, 07 |

## คำถาม 3 ข้อก่อนสร้างไฟล์ใหม่

1. **มีไฟล์ที่สองต้องใช้แล้วหรือยัง?** ถ้ายัง เขียนไว้ในไฟล์ที่ใช้ก่อน การแยกไฟล์ที่ "เผื่อไว้" ทำให้ต้องเปิดหลายไฟล์โดยไม่ได้อะไร (บท 05 แบบฝึก, บท 06 `Open Catalog`)
2. **มันรู้จักหน้าจอไหนหรือเปล่า?** ถ้ารู้จัก ไปไฟล์ของหน้านั้นใน `pages/` ถ้าใช้ได้กับทุกหน้า ไป `common.resource`
3. **มันต้องเปิด browser หรือเปล่า?** ถ้าไม่ต้องและมีตรรกะ (แปลง, คำนวณ, เทียบ) เขียนเป็น Python ใน `libraries/`

## ข้อห้ามของแต่ละที่

| ที่ | ห้ามมี | ถ้าเจอแปลว่า |
|---|---|---|
| `tests/*.robot` ส่วน Test Cases | locator, URL, `Sleep`, keyword ของ Browser library | ยังย้าย "ทำอย่างไร" ออกไม่หมด (บท 04) |
| `tests/*.robot` | `Library    Browser` | ข้ามไฟล์กลาง เสี่ยง import ซ้ำด้วยค่าตั้งต่างกัน (บท 05) |
| `tests/__init__.robot` | ตัวแปรหรือ keyword ที่หวังให้ไฟล์ข้างในใช้ | ไฟล์ข้างในมองไม่เห็น ต้องอยู่ใน resource (บท 06) |
| `resources/pages/*` | กฎธุรกิจที่ข้ามหลายหน้า, ความรู้ของหน้าอื่น | ต้องการชั้น flow (ดูหัวข้อถัดไป) |
| `resources/*.resource` | test case | Robot ปฏิเสธทั้งไฟล์ (บท 05) |
| `libraries/*.py` | `import Browser` หรือ Selenium | งาน browser มาผิดที่ และหมดข้อดีเรื่องทดสอบแยก (บท 08) |
| ทุกไฟล์ใน Git | รหัสผ่านจริง, token, ข้อมูลลูกค้าจริง | ไฟล์ถูกคัดลอกและแนบไปกับผลทดสอบได้ง่าย (บท 07) |
| ชื่อไฟล์/โฟลเดอร์ใน `tests/` | ขึ้นต้นด้วย `_` หรือ `.` โดยไม่ตั้งใจ | test ถูกข้ามเงียบ ๆ (บท 06) |

## เมื่อโปรเจกต์โตขึ้น: ไปสู่โครง 5 ชั้นของ M12

โครงในคอร์สนี้เพียงพอสำหรับเว็บไม่กี่หน้า เมื่อเจอสัญญาณเหล่านี้ให้แยกชั้นเพิ่มตาม [M12 §1](../modules/M12-robot-framework-advanced.md):

| สัญญาณ | แยกเพิ่ม |
|---|---|
| keyword ในไฟล์ของหน้าเรียก keyword ของหน้าอื่น เช่น "ค้นสินค้า → ใส่ตะกร้า → ชำระเงิน" | `flows/*_flow.resource` ลำดับงานข้ามหน้าจอ |
| ไฟล์ของหน้ามี locator เป็นสิบ ๆ ตัวจนหา keyword ไม่เจอ | `locators/<หน้า>_locators.resource` แยก locator ออกจาก keyword |
| `common.resource` มีทั้งการเปิด browser การรอแบบพิเศษ และ timeout | `core/browser.resource`, `core/waits.resource`, `core/timeouts.resource` |
| ทดสอบทั้ง UI และ API | `resources/api/*.resource` คู่กับ `resources/pages/` (ดู `tests/robot/resources/api/`) |
| สร้างข้อมูลทดสอบผ่าน API ใน setup | keyword สร้างข้อมูลใน `resources/api/` แทนการกดผ่านหน้าจอ (M16) |

โครง 5 ชั้น `locators/ → core/ → pages/ → flows/ → tests/` มีตัวอย่างที่รันได้ใน `tests/robot/solutions/workbook/L3_layers/` และฝึกใน [Workbook 3.4 และ 3.8](../exercises/robot/workbook.md)

## ✅ ตรวจโปรเจกต์ของตัวเอง

- [ ] `robot --dryrun --outputdir results tests` ผ่าน แล้ว `robot --outputdir results tests` ผ่านทั้งหมดจาก root ของ workspace
- [ ] ส่วน Test Cases ของทุกไฟล์ไม่มี `id=`, `data-testid=`, `css=`, `http`
- [ ] มีบรรทัด `Library    Browser` แค่ที่เดียวในโปรเจกต์
- [ ] `Get-ChildItem -Recurse | Select-String Passw0rd` เจอแค่ค่าเริ่มต้นของบัญชีฝึกใน `variables.py`
- [ ] `results/` อยู่ใน `.gitignore`
- [ ] ไม่มี test ไหนพึ่งผลของ test อื่น (ลองรันทีละ suite ด้วย `--suite` แล้วผ่านทุกตัว)

## แบบฝึกปิดท้าย

เพิ่มหน้าตะกร้าสินค้าให้โปรเจกต์: test 1 ตัวที่ login แล้วใส่สินค้า 1 ชิ้นลงตะกร้า และตรวจว่าตัวเลขบนไอคอนตะกร้าเป็น 1 ก่อนเขียน ให้ตอบ 3 คำถามด้านบนสำหรับทุก keyword ที่ต้องสร้าง แล้วเทียบกับ `tests/robot/resources/pages/catalog_page.resource` (keyword `Add Product To Cart`, `Cart Count Should Be`) และ `tests/robot/tests/ui/02_catalog.robot` (test `Customer Adds Product To Cart`)

<details><summary>แนวคำตอบ</summary>

- `Add Product To Cart` และ `Cart Count Should Be` อยู่บนหน้ารายการสินค้า → `resources/pages/catalog_page.resource`
- การ login ก่อนเริ่ม test ใช้ `Submit Credentials` จาก `login_page.resource` ได้ แต่ test จะช้าและพังตามหน้า login โปรเจกต์อ้างอิงจึง login ผ่าน API แล้วใส่ cookie (`Open Page As User` ใน `tests/robot/resources/common.resource`) ซึ่งเป็นเรื่องของ M12 และ M16
- test ควรใช้ผู้ใช้ใหม่ทุกครั้ง (`Create Test User`) เพื่อไม่ให้ตะกร้าของ test อื่นมาปน

</details>

## ไปต่อที่ไหน

- **M11–M12** — อ่านเป็นหนังสืออ้างอิงได้แล้ว เพราะทุกหัวข้อจะมีภาพจากการลงมือทำในคอร์สนี้
- **[Robot Framework Workbook](../exercises/robot/workbook.md)** — แบบฝึก 49 ข้อ ระดับ 1–8 เริ่มระดับ 2–3 ได้เลย
- **[Robot Assignments](../exercises/robot/assignments.md)** — งานที่ให้คะแนน A1–A5 และ Capstone
- **[Robot Framework cheat sheet](../cheatsheets/robot-cheatsheet.md)** — เปิดไว้ข้างจอระหว่างเขียน

## 📖 อ่านต่อในคู่มือช่าง

- [Field Manual หัวข้อ 3 · ไฟล์ไหนใส่อะไร — และห้ามใส่อะไร](../site/handbook/robot-framework-field-manual.html#s3) — ตารางตัดสินใจฉบับเต็มของโครง 6 ชั้น (มี `navigation/` แยกจาก `core/`) ซึ่งตารางในบทนี้ย่อมาสำหรับโครง 3 โฟลเดอร์
- [Field Manual หัวข้อ 6 · เพิ่มหน้าจอใหม่ — แตะ 4 ที่](../site/handbook/robot-framework-field-manual.html#s6) — ทำแบบฝึกปิดท้ายของบทนี้กับโครงที่ใหญ่ขึ้น
- [Field Manual หัวข้อ 7 · ย้ายโครงนี้ไปใช้กับเว็บอื่น](../site/handbook/robot-framework-field-manual.html#s7) — อะไรย้ายได้ทั้งก้อน อะไรต้องเขียนใหม่
- [คู่มือช่าง บท 15 · Anti-Pattern และ Checklist](../site/handbook/robot-framework-handbook.html#c15) — checklist ก่อนส่งงานที่ละเอียดกว่าหัวข้อ "ตรวจโปรเจกต์ของตัวเอง"

> ตัวอย่างในคู่มือช่างใช้ SeleniumLibrary และระบบสมมติ CoreApp ส่วนคอร์สนี้ใช้ Browser library กับ ShopLab หลักการเหมือนกัน แต่ชื่อ keyword ต่างกัน (เช่น `Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) Field Manual หัวข้อ 8 อธิบายว่าทั้งสองเป็นชั้นคุม browser ของ Robot คนละตัว (Selenium กับ Playwright)

[← บท 08](08-python-library-and-data-driven.md) · [สารบัญ](README.md)

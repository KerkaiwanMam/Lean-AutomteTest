# M11 — Robot Framework Fundamentals

> **Level 3 · Tools** · ⏱ 8 ชม. · Prerequisite: M07 · Reference: `tests/robot/` · RFCP syllabus

## 🎯 Learning Objectives
1. อธิบายสถาปัตยกรรม Robot Framework: **test data → keywords → libraries**
2. เขียนไฟล์ `.robot` ด้วย sections, variables (scalar/list/dict), keywords, arguments, return values
3. ใช้ **Browser library** (Playwright engine) และรู้จัก **SeleniumLibrary**
4. ใช้ **Setup/Teardown**, **Tags**, **Documentation**, **resource files**
5. ใช้ control structures: `IF/ELSE`, `FOR`, `WHILE`, `TRY/EXCEPT`, `VAR`
6. อ่าน **log.html / report.html / output.xml** เพื่อ debug
7. เลือกใช้ **standard library** ที่ติดมากับ Robot Framework ก่อนเขียน Python เอง

---

## 📖 1. แนวคิด
```
   *.robot (test cases ที่อ่านง่าย)
        │ เรียก
   User keywords (*.resource)       ← ทีม QA สร้าง "ภาษา" ของโดเมน: Login As Customer, Apply Coupon
        │ เรียก
   Library keywords                 ← Browser, RequestsLibrary, DatabaseLibrary, Collections, custom Python
        │ ควบคุม
   System Under Test (ShopLab)
```
จุดแข็ง: **keyword-driven** — test อ่านเหมือน test case manual, คนไม่ถนัดโค้ดเข้าใจได้, library ครอบคลุม web/API/DB/SSH/mobile/desktop

## 📖 2. ติดตั้ง
```powershell
python -m venv .venv ; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
rfbrowser init                  # หรือ rfbrowser init --skip-browsers แล้วใช้ BROWSER_CHANNEL=chrome
cd tests/robot
robot --outputdir results tests                       # รันทั้งหมด
robot --include smoke --outputdir results tests       # ตาม tag
robot -t "Locked Account Is Rejected" tests            # ตามชื่อ
robot --variable HEADLESS:False tests/ui/01_login.robot
```
ไม่มี Node.js ในเครื่อง? README ของ Browser library ให้อีกทาง: `pip install robotframework-browser[bb]` แล้ว `rfbrowser install` (REF-109 · คอร์สนี้ยังไม่ได้ทดลองทางนี้)

## 📖 3. โครงสร้างไฟล์
```robotframework
*** Settings ***
Documentation       Login (REQ-AUTH)
Resource            ../../resources/common.resource
Resource            ../../resources/pages/login_page.resource
Suite Setup         Open ShopLab Browser
Test Setup          New ShopLab Page    /login
Test Tags           ui    auth

*** Variables ***
${GREETING}         Hello
@{CATEGORIES}       books    electronics    fashion
&{USER}             username=customer    password=Passw0rd!

*** Test Cases ***
Locked Account Is Rejected
    [Documentation]    Guards BUG-11
    [Tags]    negative
    Submit Credentials    ${LOCKED}[username]    ${LOCKED}[password]
    Login Should Fail With    Account is locked. Please contact support.

*** Keywords ***
Submit Credentials
    [Arguments]    ${username}    ${password}
    Fill Text    ${LOGIN_USERNAME}    ${username}
    Fill Secret    ${LOGIN_PASSWORD}    $password      # ไม่แสดงรหัสผ่านใน log
    Click    ${LOGIN_BUTTON}
```
**กฎ syntax:** แยก argument ด้วย **ช่องว่าง ≥ 2 ตัว** (แนะนำ 4) · comment ด้วย `#` · ต่อบรรทัดด้วย `...`

## 📖 4. Variables
| ชนิด | ประกาศ | ใช้ |
|---|---|---|
| Scalar | `${NAME}    value` | `${NAME}` |
| List | `@{ITEMS}    a    b` | `@{ITEMS}` (กระจาย) / `${ITEMS}[0]` |
| Dict | `&{USER}    k=v` | `${USER}[username]` |
| Environment | – | `%{BASE_URL}` |
| Python expression | – | `${{ 1 + 2 }}`, `${{ [1,2,3] }}` |
| Built-in | – | `${EMPTY}`, `${NONE}`, `${TRUE}`, `${CURDIR}`, `${TEMPDIR}` |

ลำดับความสำคัญ (REF-106): command line (`--variable`) > Variable section ในไฟล์ test > resource และ variable files ที่ import (สองอย่างนี้เท่ากัน ตัวที่ import ก่อนชนะ) · ตัวแปรที่ตั้งระหว่างรันจะทับค่าเดิมใน scope ที่ตั้ง
ไฟล์ตัวแปร Python: `resources/variables.py` อ่าน env var ได้ (`BASE_URL`, `HEADLESS`, `BROWSER_CHANNEL`)

**RF 7 syntax:** `VAR    ${total}    ${0}` · `VAR    ${x}    value    scope=SUITE` (แทน `Set Suite Variable`)

## 📖 5. Browser library — คำสั่งหลัก
```
Robot Framework → Browser library (Python) → gRPC → Node.js + Playwright → browser
```
ข้างในคือ Playwright จึงใช้แนวคิดเดียวกันได้: context ต่อ test, รอ element ให้เอง และ locator ต้องตรงตัวเดียว · เมื่อมีปัญหาให้ดูสองที่ คือ log ของ Robot และ log ฝั่ง Playwright (REF-109)

| งาน | Keyword |
|---|---|
| เปิด | `New Browser    chromium    headless=True` → `New Context` → `New Page    url` |
| ไปหน้า | `Go To    url` |
| กรอก/คลิก | `Fill Text`, `Fill Secret`, `Type Text`, `Click`, `Check Checkbox`, `Select Options By` |
| อ่าน+ตรวจ (มี assertion ในตัว + auto-retry) | `Get Text    sel    ==    expected` · `Get Element Count    sel    ==    8` · `Get Url    contains    /login` · `Get Element States    sel    contains    visible` |
| รอ | `Wait For Elements State    sel    visible`, `Wait For Condition`, `Wait For Response` (ผ่าน `Promise To`) |
| Selector | `id=x`, `css=…`, `text=…`, `"exact text"`, `data-testid=…`, `xpath=…`, chain `>>`, เข้า iframe `>>>` |

**Assertion operators:** `==`, `!=`, `contains`, `not contains`, `starts`, `matches` (regex), `>`, `>=`, `validate` (python expression)

## 📖 6. Setup/Teardown & ขอบเขต
- `Suite Setup` — เปิด browser ครั้งเดียวต่อ suite · `Test Setup` — `New Context` ใหม่ต่อ test (cookie สะอาด)
- `[Teardown]    Close Context` — ทำงาน **แม้ test fail** (ใช้ cleanup)
- `__init__.robot` ในโฟลเดอร์ = setup ของทั้งโฟลเดอร์ (โปรเจกต์นี้ใช้ reset ข้อมูล)

## 📖 7. Control structures
```robotframework
FOR    ${p}    IN    @{products}
    IF    ${p}[stock] == 0    CONTINUE
    Log    ${p}[name]
END

FOR    ${i}    IN RANGE    1    5
    ...
END

IF    '${shipping}' == 'express'
    Choose Shipping    express
ELSE IF    $coupon is not None
    Apply Coupon    ${coupon}
END

TRY
    Click    id=maybe-popup-close
EXCEPT    *TimeoutError*    type=glob
    Log    no popup this time
END

WHILE    ${retries} < 3    limit=10
    ...
END
```
> `$coupon is not None` (ไม่มีวงเล็บปีกกา) = ใช้ค่าตัวแปรจริงใน Python expression → ปลอดภัยกว่า `'${coupon}' != 'None'`

## 📖 8. Logs & Reports
- `report.html` — ภาพรวม pass/fail ตาม tag/suite
- `log.html` — ทุก keyword แบบขยายได้ + screenshot ตอน fail (`run_on_failure=Take Screenshot`)
- `output.xml` — ข้อมูลดิบ ใช้ `rebot` รวมผลหลายรอบ/ส่งเข้า CI/Allure
```bash
rebot --merge results/run1/output.xml results/rerun/output.xml     # รวมผล rerun
robot --rerunfailed results/output.xml --output rerun.xml tests     # รันเฉพาะที่ fail
```

## 📖 9. SeleniumLibrary (โปรเจกต์ legacy)
ดู `tests/robot/tests/legacy/selenium_login.robot` — ต่างจาก Browser library ตรงที่ต้อง `Wait Until Element Is Visible` เอง, ไม่มี assertion operators ในตัว, ใช้ WebDriver
**การย้ายจาก Selenium → Browser:** ทำทีละ suite, สร้าง keyword ชื่อเดิมใน resource ใหม่ (adapter) เพื่อไม่ต้องแก้ test case

## 📖 10. Standard library — ของที่มีอยู่แล้ว
งานเล็ก ๆ อย่างตัดข้อความ เทียบ list หรือบวกวันที่ ไม่ต้องติดตั้งอะไรเพิ่ม Robot Framework มี library มาให้ในตัว (REF-211) `BuiltIn` ใช้ได้ทันที ตัวอื่นต้องเขียน `Library    <ชื่อ>` ก่อน

| Library | ใช้เมื่อ | Keyword ที่ใช้บ่อย |
|---|---|---|
| `BuiltIn` | ตรวจค่า แปลงชนิด ควบคุมการรัน | `Should Be Equal`, `Should Be Equal As Integers`, `Should Match Regexp`, `Evaluate`, `Wait Until Keyword Succeeds`, `Skip If` |
| `Collections` | เทียบ list และ dictionary ทั้งก้อน | `Lists Should Be Equal`, `Dictionary Should Contain Sub Dictionary`, `Dictionary Should Contain Key` |
| `String` | ตัดและค้นข้อความ | `Split String`, `Get Line`, `Get Lines Matching Regexp`, `Generate Random String` |
| `DateTime` | แปลงและคำนวณเวลา | `Get Current Date`, `Convert Date`, `Add Time To Date`, `Subtract Date From Date` |
| `OperatingSystem` | ไฟล์และโฟลเดอร์ | `Create File`, `Get File`, `File Should Exist`, `Join Path`, `Get Environment Variable` |
| `Process`, `XML` | รันโปรแกรมอื่น, อ่าน XML | `Run Process`, `Parse XML`, `Element Text Should Be` |

ดู keyword ทั้งหมดของ library ใดก็ได้โดยไม่ต้องต่อเน็ต: `libdoc Collections list` หรือ `libdoc Collections collections.html`

**ตัวอย่างจริง:** [`tests/api/standard_libraries_api.robot`](../../tests/robot/tests/api/standard_libraries_api.robot) มี 4 test ที่ใช้ library เหล่านี้ตรวจ API ของ ShopLab ข้างล่างคือส่วนที่ตรวจว่าวันที่ในเลข order ตรงกับเวลาที่สร้าง
```robotframework
${prefix}    ${date_part}    ${running_no}=    Split String    ${order_no}    -
${created}=    Convert Date    ${order.json()}[createdAt]    datetime    date_format=%Y-%m-%dT%H:%M:%S.%fZ
Should Be Equal    ${date_part}    ${created.strftime('%Y%m%d')}
${now}=    Get Current Date    UTC    result_format=datetime
${age}=    Subtract Date From Date    ${now}    ${created}
Should Be True    -5 < ${age} < 60
```
สองบรรทัดท้ายตรวจเป็น **ช่วงเวลา** ไม่ใช่ตรวจว่าเท่ากัน เพราะนาฬิกาสองเรือนไม่เคยอ่านได้มิลลิวินาทีเดียวกัน

**5 จุดที่พลาดบ่อย** (ลองบน Robot Framework 7.5.1 แล้ว)
| เขียนแบบนี้ | ได้ผลอย่างไร | ควรเขียน |
|---|---|---|
| `Should Be Equal    1    ${1}` | ล้ม: `1 (string) != 1 (integer)` | `Should Be Equal As Integers` หรือระบุ `type=` |
| `Lists Should Be Equal` กับข้อมูลที่ไม่รับประกันลำดับ | ล้มแม้สมาชิกครบ | เพิ่ม `ignore_order=True` ถ้า requirement ไม่ได้กำหนดลำดับ |
| `GET On Session    shoplab    /api/products?page=0&sort=cheap` | error ว่าไม่มี argument `url` เพราะ Robot อ่านข้อความก่อน `=` เป็นชื่อ argument | ส่ง query ผ่าน `params=` หรือเขียน `url=` นำหน้า |
| `Get File` กับ CSV ที่ export ให้ Excel | ตัวอักษรแรกมี BOM ที่มองไม่เห็น หัวตารางจึงไม่เท่ากับ `sku` | `encoding=UTF-8-SIG` |
| `Get Current Date` เทียบกับเวลาจาก API | ต่างกันตาม time zone ของเครื่องที่รัน | `Get Current Date    UTC` |

**เมื่อไรควรเลิกใช้:** ถ้าต้องเรียก `Evaluate` ซ้อนกันหลายชั้น หรือ keyword เริ่มยาวกว่าโค้ด Python ที่ทำงานเดียวกัน ให้ย้ายไปเป็น Python library (M12 §2) แล้วเขียน unit test ให้มัน

---

## 🧪 Lab 11.1 — Suite แรก (60 นาที)
เขียน `my_catalog.robot`: search "coffee" (1 รายการ), category home (5), Thai search "เมาส์" — ใช้ selector ใน `catalog_page.resource`

## 🧪 Lab 11.2 — Resource file & keywords (60 นาที)
สร้าง `register_page.resource` ที่มี keyword `Register New Customer` (รับ dict) และ `Field Error Should Be` · เขียน 5 test case ของการสมัคร (happy path, password mismatch, duplicate username, อายุ 17, empty form)

## 🧪 Lab 11.3 — Control flow (45 นาที)
เขียน test ที่วน FOR ทุกหมวดหมู่จาก `GET /api/categories` (ผ่าน RequestsLibrary) แล้วตรวจจำนวนการ์ดใน UI ตรงกับ count จาก API

## 🧪 Lab 11.4 — อ่าน log (20 นาที)
เปิด Bug Mode รัน `03_cart_pricing.robot` แล้วใช้ `log.html` หาว่า R4 fail เพราะค่าอะไรต่างกัน (ดู screenshot ที่ฝังไว้)

## 🧪 Lab 11.5 — ตรวจไฟล์ CSV ด้วย standard library (ส่วนเสริม ~40 นาที)
API `GET /api/admin/products/export.csv` ส่งรายการสินค้าเป็น CSV เขียน suite `export_api.robot` ที่ตรวจไฟล์นี้ โดย **ห้ามเขียน Python library ใหม่**
1. บันทึกไฟล์ไว้ใน `${OUTPUT_DIR}` เพื่อเก็บเป็นหลักฐาน แล้วอ่านกลับมาตรวจ
2. ตรวจหัวตาราง และตรวจว่า SKU ไม่ซ้ำกัน (`Collections`)
3. เทียบ SKU ทั้งหมดในไฟล์กับ SKU จาก `GET /api/products` ที่อ่านครบทุกหน้า โดยไม่สนลำดับ
4. ทำให้ test ล้มหนึ่งครั้ง (เช่น ลบ SKU ออกจาก list ก่อนเทียบ) แล้วดูว่าข้อความ error บอกได้ไหมว่า SKU ไหนหายไป

**ส่งมอบ:** `export_api.robot` และข้อความ error จากข้อ 4

---

## ✅ Check Your Understanding
1. ทำไม `Fill Secret` ดีกว่า `Fill Text` สำหรับรหัสผ่าน?
2. `${USER}[username]` กับ `&{USER}` ต่างกันอย่างไร?
3. `[Teardown]` ทำงานเมื่อ test fail หรือไม่?
4. `Get Text    sel    ==    x` ต่างจาก `${t}= Get Text sel` + `Should Be Equal ${t} x` อย่างไร?
5. ลำดับความสำคัญของตัวแปรจาก command line vs Variables section?
6. `Should Be Equal    ${resp.json()}[total]    28` ล้ม ทั้งที่ API ตอบ 28 เพราะอะไร?
7. เขียน `GET On Session    shoplab    /api/products?sort=price_asc` แล้ว Robot บอกว่าไม่มี argument `url` แก้อย่างไร?

<details><summary>เฉลย</summary>

1. keyword นี้ไม่บันทึกค่าลับลงใน log ของ Robot (log.html/output.xml) — ป้องกันข้อมูลลับรั่วจาก report · **ข้อควรระวัง:** ถ้าเปิด Playwright debug log ค่าลับจะโผล่เป็นข้อความธรรมดาใน debug log นั้น · ส่งค่าได้ 3 แบบ: ตัวแปรท้องถิ่นแบบ `$password` (ไม่มีวงเล็บปีกกา), ตัวแปรสภาพแวดล้อมแบบ `%PASSWORD`, หรือชนิด `Secret` ใน Robot Framework 7.4+ (วิธีที่ไลบรารีแนะนำ)
2. `${USER}[username]` เข้าถึงค่าใน dict · `&{USER}` ใช้ประกาศ หรือกระจาย dict เป็น named arguments
3. ทำงานเสมอ — จึงใช้สำหรับ cleanup
4. แบบแรก **retry** จนตรงหรือ timeout (assertion engine) · แบบหลังอ่านครั้งเดียว อาจ flaky
5. command line ชนะ
6. ค่าจาก JSON เป็น integer ส่วน `28` ที่พิมพ์ใน `.robot` เป็น string ใช้ `Should Be Equal As Integers` หรือเขียน `${28}`
7. Robot เห็น `=` จึงตีความข้อความข้างหน้าเป็นชื่อ argument ให้ส่ง `params=sort=price_asc` หรือส่ง dictionary ผ่าน `params=`
</details>

> 🪜 เพิ่งเริ่ม Robot Framework? ทำ [Robot Framework ทีละขั้น](../robot-step-by-step/README.md) ก่อนหรือคู่กับโมดูลนี้ — 9 บทที่สอนพิมพ์ รัน อ่านผล และแบ่งไฟล์/โฟลเดอร์ทีละขั้น จากไฟล์เดียวจนเป็นโปรเจกต์ `tests/` + `resources/pages/` + `libraries/`

> 🏋️ แบบฝึกเพิ่มเติมตั้งแต่ระดับเริ่มต้นถึงระดับโปร (49 แบบฝึก ใช้คู่กับคู่มือ Robot Framework 22 บท และ SeleniumLibrary · 3.7 XPath แกะเอง · 3.5 เทียบการรอของ SeleniumLibrary กับ Browser library ที่โมดูลนี้ใช้ · ระดับ 8 = pabot, วัด flaky, ด่านกันพลาด, ตัดสินว่าจะ automate อะไร) อยู่ที่ [Robot Framework Workbook](../exercises/robot/workbook.md) · งานที่ให้คะแนน: [Robot Framework Assignments](../exercises/robot/assignments.md)

## 📋 Skills Checklist
- [ ] เขียน .robot ที่มี Settings/Variables/Test Cases/Keywords ถูกต้อง
- [ ] ใช้ Browser library + assertion operators
- [ ] ใช้ resource files แยก locator ออกจาก test
- [ ] ใช้ IF/FOR/TRY และ setup/teardown ได้
- [ ] อ่าน log.html หาสาเหตุ fail ได้
- [ ] เลือก keyword จาก standard library ได้ถูกตัวก่อนเขียน Python เอง

## 🚀 Real-world Notes
- ตั้ง **naming convention** ของ keyword ทั้งทีม (เช่น `<Verb> <Object>`: `Apply Coupon`, `Cart Count Should Be`)
- ใช้ **RobotCode** extension (VS Code/PyCharm) — autocomplete, go-to-definition, debugger
- ใช้ **Robocop** (lint) และ **Robotidy** (format) ใน CI

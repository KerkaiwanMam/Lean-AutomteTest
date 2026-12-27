# 06 · แยกโฟลเดอร์และ `__init__.robot`

> ⏱ 90 นาที · เพิ่ม test ของหน้ารายการสินค้า แล้วจัดโปรเจกต์เป็นโฟลเดอร์ `tests/` กับ `resources/pages/` ใช้ `__init__.robot` เปิด browser ครั้งเดียวให้ทุก suite กำหนดลำดับการรันด้วยเลขนำหน้า และเรียนรู้ว่าทำไมรันไฟล์เดี่ยวแล้วพัง · เฉลย: `tests/robot-step-by-step/step06/`

## เป้าหมาย

1. จัดไฟล์เป็นโฟลเดอร์ตามหน้าที่: `tests/` เก็บ suite, `resources/` เก็บไฟล์กลาง, `resources/pages/` เก็บไฟล์ของแต่ละหน้า
2. ใช้ `__init__.robot` ตั้งค่าที่ใช้กับทั้งโฟลเดอร์ และบอกได้ว่ามันใส่อะไรได้และไม่ได้
3. อธิบายว่า Robot ตั้งชื่อ suite และเรียงลำดับการรันอย่างไร และไฟล์/โฟลเดอร์แบบไหนถูกข้าม
4. รันทั้งโฟลเดอร์ รันบาง suite ด้วย `--suite` และรู้ว่าทำไมไม่ควรรันไฟล์เดี่ยวตรง ๆ

## ทำไมต้องรู้เรื่องนี้

เมื่อมีหลายหน้า ไฟล์ `.robot` และ `.resource` จะวางปนกันในโฟลเดอร์เดียวจนหาไม่เจอ และทุกไฟล์ test ต้องเขียน `Suite Setup    Open Test Browser` ซ้ำ ซึ่งยังเปิด browser ใหม่ **ทุกไฟล์** ทำให้ช้า Robot แก้ทั้งสองเรื่องด้วยกฎข้อเดียว: **โฟลเดอร์ก็เป็น suite ได้** (User Guide §2.4.2)

## ขั้นที่ 1 — วางโครงโฟลเดอร์

```
workspace/
├── .gitignore
├── resources/
│   ├── common.resource          ← ย้ายมาจากบท 05 (ไม่ต้องแก้)
│   └── pages/
│       ├── login_page.resource  ← ย้ายมาจากบท 05 (แก้ path ของ Resource)
│       └── catalog_page.resource← ใหม่
└── tests/
    ├── __init__.robot           ← ใหม่: ตั้งค่าของทั้งโฟลเดอร์ tests
    ├── 01__login.robot          ← ย้ายมาจาก login.robot
    └── 02__catalog.robot        ← ใหม่
```

หลักการแบ่ง:

| โฟลเดอร์ | ใส่อะไร | ไม่ใส่อะไร |
|---|---|---|
| `tests/` | ไฟล์ `.robot` ที่มี test (และ `__init__.robot`) | locator, keyword ที่ไฟล์อื่นต้องใช้ |
| `resources/` | ไฟล์กลางที่ทุกหน้าใช้ | ความรู้ของหน้าใดหน้าหนึ่ง |
| `resources/pages/` | ไฟล์ละ 1 หน้าจอ: locator + keyword ของหน้านั้น | กฎธุรกิจที่ข้ามหลายหน้า |
| `results/` | ผลการรัน (สร้างอัตโนมัติ) | ไม่เก็บเข้า Git |

สร้าง `.gitignore` ที่ root ของ workspace ด้วยบรรทัดเดียว:

```
results/
```

## ขั้นที่ 2 — ย้ายไฟล์และแก้ path

1. ย้าย `resources/login_page.resource` ไปที่ `resources/pages/login_page.resource`
2. แก้บรรทัด `Resource` ในไฟล์นั้น เพราะตอนนี้ `common.resource` อยู่สูงขึ้นไป 1 ชั้น:

ไฟล์ `tests/robot-step-by-step/step06/resources/pages/login_page.resource`

```robotframework
*** Settings ***
Documentation       หน้า /login: locator และการกระทำบนหน้านี้อยู่ที่นี่ที่เดียว
Resource            ../common.resource


*** Variables ***
${USERNAME_FIELD}   id=username
${PASSWORD_FIELD}   id=password
${LOGIN_BUTTON}     data-testid=login-button
${LOGIN_ERROR}      data-testid=login-error
${NAV_USERNAME}     data-testid=nav-username


*** Keywords ***
Submit Credentials
    [Arguments]    ${username}    ${password}
    Fill Text    ${USERNAME_FIELD}    ${username}
    Fill Secret    ${PASSWORD_FIELD}    $password
    Click    ${LOGIN_BUTTON}

Logged In User Should Be
    [Arguments]    ${username}
    Get Text    ${NAV_USERNAME}    contains    ${username}

Login Should Fail With
    [Arguments]    ${message}
    Get Text    ${LOGIN_ERROR}    ==    ${message}
    Get Url    contains    /login
```

`../` แปลว่า "ขึ้นไป 1 โฟลเดอร์" นับจากโฟลเดอร์ของไฟล์นี้ (`resources/pages/`) จึงได้ `resources/common.resource`

## ขั้นที่ 3 — ไฟล์ของหน้าใหม่: catalog_page.resource

หน้ารายการสินค้าโหลดข้อมูลหลังหน้าเปิด จึงต้องรอให้รายการโหลดเสร็จก่อนนับ keyword `Wait For Product List` รอจนตัวโหลดหายและข้อความสรุปผลมีค่า (ลอกแบบจาก `tests/robot/resources/pages/catalog_page.resource`)

ไฟล์ `tests/robot-step-by-step/step06/resources/pages/catalog_page.resource`

```robotframework
*** Settings ***
Documentation       หน้ารายการสินค้า (/)
Resource            ../common.resource


*** Variables ***
${SEARCH_INPUT}         data-testid=search-input
${SEARCH_BUTTON}        data-testid=search-button
${CATEGORY_SELECT}      data-testid=category-select
${PRODUCT_CARD}         data-testid=product-card
${RESULT_SUMMARY}       data-testid=result-summary
${LOADING}              data-testid=loading


*** Keywords ***
Wait For Product List
    Wait For Elements State    ${LOADING}    hidden
    Wait For Condition    Text    ${RESULT_SUMMARY}    !=    ${EMPTY}

Search Products
    [Arguments]    ${term}
    Fill Text    ${SEARCH_INPUT}    ${term}
    Click    ${SEARCH_BUTTON}
    Wait For Product List

Filter By Category
    [Arguments]    ${category}
    Select Options By    ${CATEGORY_SELECT}    value    ${category}
    Wait For Product List

Product Count Should Be
    [Arguments]    ${count}
    Get Element Count    ${PRODUCT_CARD}    ==    ${count}
```

## ขั้นที่ 4 — `__init__.robot`: ตั้งค่าของทั้งโฟลเดอร์

ไฟล์ชื่อ `__init__.robot` ในโฟลเดอร์ คือไฟล์ตั้งค่าของ suite ที่เป็นโฟลเดอร์นั้น (User Guide §2.4.2 "Suite initialization files")

ไฟล์ `tests/robot-step-by-step/step06/tests/__init__.robot`

```robotframework
*** Settings ***
Documentation       ตั้งค่าของทั้งโฟลเดอร์ tests
Resource            ../resources/common.resource
Suite Setup         Open Test Browser
Suite Teardown      Close Browser
Test Teardown       Close Context
```

- `Suite Setup` ของไฟล์นี้ทำงาน **ครั้งเดียวก่อนทุก suite ในโฟลเดอร์** browser จึงเปิดครั้งเดียวแทนการเปิดไฟล์ละครั้ง
- `Test Teardown` ในไฟล์นี้เป็น **ค่าเริ่มต้น** ของทุก test ในโฟลเดอร์ ไฟล์ข้างในเขียนทับได้ถ้าต้องการ
- **ใส่ได้:** Documentation, Metadata, Suite Setup/Teardown, Test Setup/Teardown, Test Tags, Test Timeout, การ import
- **ใส่ไม่ได้:** test case และ `Test Template`
- **ข้อควรระวัง:** ตัวแปรและ keyword ที่ประกาศใน `__init__.robot` ไฟล์ข้างในมองไม่เห็น ของที่ต้องใช้ร่วมกันต้องอยู่ใน resource file เสมอ

## ขั้นที่ 5 — ไฟล์ test สองไฟล์

ไฟล์ `tests/robot-step-by-step/step06/tests/01__login.robot`

```robotframework
*** Settings ***
Resource            ../resources/pages/login_page.resource
Test Setup          Open Page    /login
Test Tags           login


*** Test Cases ***
Customer Can Log In
    [Tags]    smoke
    Submit Credentials    customer    Passw0rd!
    Logged In User Should Be    customer

Wrong Password Is Rejected
    [Tags]    negative
    Submit Credentials    customer    wrong-password
    Login Should Fail With    Invalid username or password

Locked Account Is Rejected
    [Tags]    negative
    Submit Credentials    locked    Passw0rd!
    Login Should Fail With    Account is locked. Please contact support.
```

ไฟล์ `tests/robot-step-by-step/step06/tests/02__catalog.robot`

```robotframework
*** Settings ***
Resource            ../resources/pages/catalog_page.resource
Test Setup          Open Catalog
Test Tags           catalog


*** Test Cases ***
First Page Shows Eight Products
    [Tags]    smoke
    Product Count Should Be    8

Search Finds One Coffee Product
    Search Products    coffee
    Product Count Should Be    1

Books Category Shows Six Products
    Filter By Category    books
    Product Count Should Be    6


*** Keywords ***
Open Catalog
    Open Page    /
    Wait For Product List
```

- ไม่มี `Suite Setup` และ `Test Teardown` แล้ว เพราะ `__init__.robot` ทำให้
- `Open Catalog` อยู่ในไฟล์ test ได้ เพราะใช้แค่ไฟล์นี้ (ถ้าวันหน้ามีไฟล์อื่นต้องใช้ ค่อยย้ายไป `catalog_page.resource`)
- ตัวเลข 8 สินค้าต่อหน้า, ผลค้น `coffee` 1 รายการ และหมวด `books` 6 รายการ มาจากข้อมูล seed ของ ShopLab (ตรงกับ `tests/robot/tests/ui/02_catalog.robot` และ `GET /api/categories`) จึงต้อง reset ข้อมูลก่อนรัน

## ขั้นที่ 6 — รันทั้งโฟลเดอร์

สั่งรันจาก `workspace/` โดยให้ **โฟลเดอร์** `tests` เป็นเป้าหมาย:

```powershell
robot --outputdir results tests
```

```
==============================================================================
Tests :: ตั้งค่าของทั้งโฟลเดอร์ tests
==============================================================================
Tests.Login
==============================================================================
Customer Can Log In                                                   | PASS |
Wrong Password Is Rejected                                            | PASS |
Locked Account Is Rejected                                            | PASS |
Tests.Login                                                           | PASS |
3 tests, 3 passed, 0 failed
==============================================================================
Tests.Catalog
==============================================================================
First Page Shows Eight Products                                       | PASS |
Search Finds One Coffee Product                                       | PASS |
Books Category Shows Six Products                                     | PASS |
Tests.Catalog                                                         | PASS |
3 tests, 3 passed, 0 failed
==============================================================================
Tests :: ตั้งค่าของทั้งโฟลเดอร์ tests                                 | PASS |
6 tests, 6 passed, 0 failed
==============================================================================
```

อ่านผล:

- **suite เป็นต้นไม้:** `Tests` (โฟลเดอร์) มีลูก 2 ตัว `Tests.Login` และ `Tests.Catalog` (ไฟล์) ชื่อเต็มใช้ `.` คั่นแต่ละชั้น
- **เลขนำหน้าหายไป:** ไฟล์ชื่อ `01__login.robot` แต่ suite ชื่อ `Login` User Guide §2.4.3 กำหนดว่าส่วนหน้า **ขีดล่าง 2 ตัว** เป็นตัวกำหนดลำดับ และถูกตัดออกจากชื่อ
- **ลำดับการรัน:** suite ในโฟลเดอร์เดียวกันรันตามชื่อไฟล์หรือโฟลเดอร์เรียงตามตัวอักษร (ไม่สนตัวพิมพ์เล็กใหญ่) เลขนำหน้าจึงเป็นวิธีกำหนดลำดับที่ User Guide แนะนำ (§3.2.1)

> 💡 อย่าพึ่งลำดับ! เลขนำหน้ามีไว้ให้รายงานอ่านง่าย ไม่ใช่ให้ test ของไฟล์ 02 ใช้ข้อมูลที่ไฟล์ 01 สร้างไว้ test ที่ต้องรันตามลำดับจะพังเมื่อรันแยกหรือรันขนาน (M12 §5, M16)

## ขั้นที่ 7 — รันเฉพาะบางส่วนอย่างถูกวิธี

```powershell
robot --outputdir results --suite catalog tests        # เฉพาะ suite Catalog แต่ยังผ่าน __init__.robot
robot --outputdir results --include smoke tests        # smoke ของทุก suite → 2 test
```

ทั้งสองแบบชี้ไปที่ **โฟลเดอร์** `tests` แล้วค่อยกรอง Robot จึงยังอ่าน `__init__.robot` และเปิด browser ให้

## ผิดบ่อย

**รันไฟล์เดี่ยวตรง ๆ** เช่น `robot tests/02__catalog.robot` — ทุก test fail:

```
First Page Shows Eight Products                                       | FAIL |
Setup failed:
Error: browserType.launch: Executable doesn't exist at ...\chrome-headless-shell.exe
```

เพราะเมื่อรันไฟล์หรือโฟลเดอร์ย่อยโดยตรง Robot **ข้าม `__init__.robot` ของโฟลเดอร์ที่อยู่สูงกว่า** (User Guide §2.4.2) `Open Test Browser` จึงไม่ถูกเรียก พอ `New Page` ไม่เจอ browser ที่เปิดไว้ Browser library จะเปิด chromium ของ Playwright เองโดยไม่มี `channel=chrome` และบนเครื่องที่ข้ามการโหลด browser ก็หาไฟล์ไม่เจอ (บนเครื่องที่โหลดไว้ test อาจผ่าน แต่ไม่ได้ใช้ค่าตั้งที่เรากำหนด) ทางแก้: รันโฟลเดอร์แล้วกรองด้วย `--suite` หรือ `--test` แบบขั้นที่ 7

**ไฟล์ที่ชื่อขึ้นต้นด้วย `_` หรือ `.` ไม่ถูกรัน** — User Guide §2.4.2: ไฟล์และโฟลเดอร์ที่ชื่อขึ้นต้นด้วย `.` หรือ `_` ถูกข้ามเมื่อรันทั้งโฟลเดอร์ (ทดสอบแล้ว: `_draft.robot` และโฟลเดอร์ `_wip/` ไม่ถูกรัน) ใช้ประโยชน์ได้ เช่นเก็บ test ที่ยังเขียนไม่เสร็จไว้ใน `_wip/` แต่ถ้าตั้งชื่อแบบนี้โดยไม่ตั้งใจ test จะ "หายไป" เงียบ ๆ

**ประกาศตัวแปรใน `__init__.robot` แล้วหวังให้ไฟล์ข้างในใช้** — ได้ error `Variable '${...}' not found.` ย้ายไป resource file

**ลืมแก้ `../` หลังย้ายไฟล์** — เจอ `[ ERROR ] ... Resource file '...' does not exist.` แบบบท 05 นับชั้นจากตำแหน่งใหม่ของไฟล์

## ✅ ตรวจตัวเอง

- [ ] `robot --outputdir results tests` ได้ `6 tests, 6 passed, 0 failed` และ suite ชื่อ `Tests.Login`, `Tests.Catalog`
- [ ] `--suite catalog` รันได้ 3 test ผ่าน แต่ `robot tests/02__catalog.robot` fail ตอน setup และอธิบายได้ว่าทำไม
- [ ] ไม่มีไฟล์ test ไหนมี `Suite Setup    Open Test Browser` เหลืออยู่
- [ ] `git status` ไม่เห็นโฟลเดอร์ `results/`

## แบบฝึก

1. เปลี่ยนชื่อ `02__catalog.robot` เป็น `00__catalog.robot` แล้วรันทั้งโฟลเดอร์ ลำดับใน console เปลี่ยนอย่างไร และชื่อ suite เปลี่ยนไหม
2. เพิ่ม `Test Tags    ui` ใน `__init__.robot` แล้วรัน `--include ui` ได้กี่ test เพราะอะไร

<details><summary>แนวคำตอบ</summary>

1. Catalog รันก่อน Login แต่ชื่อ suite ยังเป็น `Tests.Catalog` เพราะเลขนำหน้าถูกตัดทิ้ง
2. ได้ 6 test เพราะ `Test Tags` ใน `__init__.robot` ติด tag ให้ทุก test ในโฟลเดอร์และโฟลเดอร์ย่อย (User Guide §2.4.2)

</details>

## สรุป

- โฟลเดอร์คือ suite · `__init__.robot` คือ Settings ของโฟลเดอร์ ใช้ทำ setup ครั้งเดียวและค่าเริ่มต้นของทุก test
- `tests/` เก็บ suite · `resources/` เก็บไฟล์กลาง · `resources/pages/` ไฟล์ละหน้าจอ · `results/` ไม่เข้า Git
- `01__` กำหนดลำดับและถูกตัดจากชื่อ · ไฟล์ที่ขึ้นต้นด้วย `_` หรือ `.` ถูกข้าม
- รันโฟลเดอร์แล้วกรอง อย่ารันไฟล์เดี่ยวที่พึ่ง `__init__.robot`

## 📖 อ่านต่อในคู่มือช่าง

- [คู่มือช่าง บท 8 · สถาปัตยกรรม: แยกเป็นชั้น แล้วห้ามเรียกย้อน](../site/handbook/robot-framework-handbook.html#c8) — เหตุผลของการแยกโฟลเดอร์ และกฎ "ชั้นล่างห้ามรู้จักชั้นบน"
- [คู่มือช่าง บท 16 · Suite, Library, Resource และ Variable file](../site/handbook/robot-framework-handbook.html#c16) — suite แบบโฟลเดอร์และไฟล์ `__init__.robot`
- [คู่มือช่าง บท 18 · การรันและจัดการผลลัพธ์ขั้นสูง](../site/handbook/robot-framework-handbook.html#c18) — `--suite`, การรันซ้ำเฉพาะตัวที่ fail (`--rerunfailed`) และการรวมผลด้วย `rebot`

> ตัวอย่างในคู่มือช่างใช้ SeleniumLibrary และระบบสมมติ CoreApp ส่วนคอร์สนี้ใช้ Browser library กับ ShopLab หลักการเหมือนกัน แต่ชื่อ keyword ต่างกัน (เช่น `Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) Field Manual หัวข้อ 8 อธิบายว่าทั้งสองเป็นชั้นคุม browser ของ Robot คนละตัว (Selenium กับ Playwright)

[← บท 05](05-split-into-resource-files.md) · [บท 07 →](07-config-and-environments.md)

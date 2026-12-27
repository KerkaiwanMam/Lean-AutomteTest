# 05 · แยกไฟล์ครั้งแรก: resource file

> ⏱ 90 นาที · แยก "ทดสอบอะไร" (ไฟล์ test) ออกจาก "ทำอย่างไร" (resource file) ย้าย locator และ keyword ของหน้า login ไปไฟล์ของมันเอง ย้ายการตั้งค่า browser ไปไฟล์กลาง และตรวจทั้งหมดด้วย `--dryrun` ก่อนรันจริง · เฉลย: `tests/robot-step-by-step/step05/`

## เป้าหมาย

1. สร้างไฟล์ `.resource` และ import ด้วย `Resource` ใน Settings
2. บอกได้ว่า path ใน `Resource` นับจากไหน และอ่าน error เมื่อ path ผิด
3. แบ่งเนื้อหาเป็น 2 ไฟล์ตามหน้าที่: ไฟล์กลาง (`common.resource`) และไฟล์ของหน้า (`login_page.resource`)
4. ใช้ `robot --dryrun` ตรวจ import ชื่อ keyword และจำนวน argument ก่อนรันจริง และรู้ว่ามันตรวจอะไรไม่ได้

## ทำไมต้องแยกไฟล์

ในบท 04 ไฟล์เดียวมีทั้ง test, locator, keyword และการตั้งค่า browser เมื่อเพิ่มหน้า catalog จะเกิดปัญหา 3 ข้อ:

1. **ใช้ซ้ำไม่ได้** — test ของหน้า catalog ที่ต้อง login ก่อนเรียก `Submit Credentials` ไม่ได้ เพราะ keyword อยู่ในไฟล์ `login.robot` และ Robot ไม่ให้ไฟล์ test import ไฟล์ test อื่น
2. **แก้หลายที่** — การตั้งค่า `New Browser` จะถูกคัดลอกไปทุกไฟล์
3. **อ่านยาก** — คนที่อยากรู้ว่า "ทดสอบอะไรบ้าง" ต้องเลื่อนผ่าน locator และ keyword

**resource file** คือไฟล์ที่เก็บ keyword และตัวแปรไว้ให้ไฟล์อื่น import ไปใช้ ตาม User Guide §2.8.1 resource file **มี test ไม่ได้** และแนะนำให้ใช้นามสกุล `.resource`

## ขั้นที่ 1 — วางแผนว่าอะไรไปไหน

ก่อนย้าย ให้แบ่งทุกบรรทัดของ `login.robot` จากบท 04 เป็น 3 กอง:

| ของในไฟล์เดิม | ใช้กับทุกหน้า? | ไปไฟล์ |
|---|---|---|
| `Library    Browser`, `${BASE_URL}`, การเปิด browser, การเปิดหน้า | ใช่ | `resources/common.resource` |
| locator ของหน้า login, `Submit Credentials`, `Logged In User Should Be`, `Login Should Fail With` | เฉพาะหน้า login | `resources/login_page.resource` |
| ชื่อ test, tag, Setup/Teardown ของ suite นี้ | — | `login.robot` (คงไว้) |

## ขั้นที่ 2 — ไฟล์กลาง common.resource

สร้างโฟลเดอร์ `resources` แล้วสร้างไฟล์:

ไฟล์ `tests/robot-step-by-step/step05/resources/common.resource`

```robotframework
*** Settings ***
Documentation       สิ่งที่ทุก suite ใช้ร่วมกัน: import Browser ที่เดียว, URL, เปิด/ปิด browser
Library             Browser


*** Variables ***
${BASE_URL}         http://localhost:3000


*** Keywords ***
Open Test Browser
    New Browser    chromium    headless=True    channel=chrome

Open Page
    [Arguments]    ${path}=/
    New Page    ${BASE_URL}${path}
```

- **import Browser ที่ไฟล์นี้ไฟล์เดียว** ไฟล์อื่นที่ต้องใช้ keyword ของ browser ให้ import `common.resource` แทน ถ้าแต่ละไฟล์ import `Browser` เองด้วยค่าตั้งต่างกัน Robot จะเตือนว่า library ถูก import ด้วย argument ต่างกัน (โปรเจกต์อ้างอิงแก้เรื่องนี้ด้วยไฟล์ `tests/robot/resources/browser.resource` ดู M12 §1)
- `${path}=/` คือ argument ที่มี **ค่าเริ่มต้น** เรียก `Open Page` เฉย ๆ จะเปิดหน้าแรก เรียก `Open Page    /login` จะเปิดหน้า login

## ขั้นที่ 3 — ไฟล์ของหน้า login_page.resource

ไฟล์ `tests/robot-step-by-step/step05/resources/login_page.resource`

```robotframework
*** Settings ***
Documentation       หน้า /login: locator และการกระทำบนหน้านี้อยู่ที่นี่ที่เดียว
Resource            common.resource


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

**path นับจากไฟล์ที่เขียนบรรทัด `Resource`** ไม่ใช่จากโฟลเดอร์ที่สั่งรัน ไฟล์นี้อยู่ใน `resources/` เหมือน `common.resource` จึงเขียนแค่ `common.resource` (User Guide §2.8.1: path แบบสัมพัทธ์ค้นจากโฟลเดอร์ของไฟล์ที่ import ก่อน แล้วจึงค้นใน module search path ของ Python)

ไฟล์นี้ import `common.resource` เอง เพราะ keyword ของมันเรียก `Fill Text`, `Click` ของ Browser library ไฟล์ที่ import `login_page.resource` จะได้ทุกอย่างที่ `common.resource` มีไปด้วย

## ขั้นที่ 4 — ไฟล์ test ที่เหลือแค่ "ทดสอบอะไร"

ไฟล์ `tests/robot-step-by-step/step05/login.robot`

```robotframework
*** Settings ***
Documentation       ไฟล์ test เหลือแค่ "ทดสอบอะไร"
Resource            resources/login_page.resource
Suite Setup         Open Test Browser
Suite Teardown      Close Browser
Test Setup          Open Page    /login
Test Teardown       Close Context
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

ไฟล์ test เหลือ 25 บรรทัด และไม่มีทั้ง `Library` และ locator สายการ import เป็นแบบนี้:

```
login.robot
  └─ Resource  resources/login_page.resource     → Submit Credentials, Login Should Fail With, ...
       └─ Resource  common.resource              → Open Test Browser, Open Page, ${BASE_URL}
            └─ Library  Browser                  → New Browser, Fill Text, Click, Close Context, ...
```

`Close Browser` และ `Close Context` ใน Settings ของ `login.robot` เรียกได้เพราะ Browser ถูก import ต่อกันมาตามสายนี้

## ขั้นที่ 5 — ตรวจก่อนรันด้วย `--dryrun`

พอมีหลายไฟล์ จุดที่พังง่ายที่สุดคือ "รอยต่อ" ระหว่างไฟล์: path ของ `Resource` ผิด ชื่อ keyword พิมพ์ไม่ตรงกับที่ประกาศ หรือส่ง argument ไม่ครบ ทั้งหมดนี้ตรวจได้โดย **ไม่ต้องเปิด browser และไม่ต้องให้ ShopLab ทำงาน**:

```powershell
robot --dryrun --outputdir results login.robot
```

`--dryrun` อ่านทุกไฟล์ ตาม import ทุกบรรทัด แล้ว "เดิน" ผ่านทุก test โดยตรวจว่า keyword ทุกตัวที่เรียกมีอยู่จริงและได้ argument ถูกจำนวน แต่ **ไม่ทำงานจริง** ของ keyword จาก library (ไม่เปิด browser ไม่คลิก ไม่กรอก) จึงเสร็จเร็ว บนเครื่องที่เขียนบทนี้ dry run ใช้ 1.7 วินาที รันจริง 3.5 วินาที ส่วนต่างยิ่งมากเมื่อ test มากขึ้น หรือเมื่อระบบจริงต้อง login ผ่านหลายขั้นก่อนเริ่ม

ลองทำให้พังทีละแบบ แล้วดูว่า dry run จับได้อย่างไร (แก้กลับทุกครั้ง):

| ทำให้พังแบบนี้ | dry run รายงาน |
|---|---|
| ใน `login.robot` พิมพ์ `Submit Credential` (ขาด s) | `No keyword with name 'Submit Credential' found. Did you mean: login_page.Submit Credentials` |
| ส่ง argument เกินให้ `Login Should Fail With` | `Keyword 'login_page.Login Should Fail With' expected 1 argument, got 2.` |
| path `resource/login_page.resource` (ขาด s) | `[ ERROR ] ... Resource file 'resource\login_page.resource' does not exist.` แล้วทุก test fail |
| เปลี่ยน locator ใน `login_page.resource` เป็น `id=usernameX` | **ผ่าน** — dry run ไม่เปิดหน้าเว็บ จึงไม่รู้ว่า locator หาไม่เจอ |

แถวสุดท้ายสำคัญที่สุด: **dry run ผ่าน ไม่ได้แปลว่า test ผ่าน** มันบอกแค่ว่าโครงต่อกันถูก ส่วนพฤติกรรมของหน้าเว็บ (locator, การรอ, ข้อความ) ต้องรันจริงเท่านั้น

ทำให้เป็นนิสัย: แก้ไฟล์เสร็จ → `--dryrun` → ผ่านแล้วค่อยรันจริง (และรันจริงทีละ test ด้วย `--test "ชื่อ test"` ระหว่างแก้)

ตัวเลือกนี้อธิบายไว้ใน User Guide §3.5.6 "Dry run" ผลในตารางข้างบนมาจากการรันจริงบน Robot Framework 7.5.1

## ขั้นที่ 6 — รันจริง

```powershell
robot --outputdir results login.robot
```

ผลที่ควรเห็น: 3 test ผ่าน เหมือนบท 04 ทุกอย่าง **การแยกไฟล์ที่ดีไม่เปลี่ยนผลของ test** ถ้าผลเปลี่ยน แปลว่าย้ายอะไรผิดที่

```
Customer Can Log In                                                   | PASS |
Wrong Password Is Rejected                                            | PASS |
Locked Account Is Rejected                                            | PASS |
Login :: ไฟล์ test เหลือแค่ "ทดสอบอะไร"                               | PASS |
3 tests, 3 passed, 0 failed
```

## ผิดบ่อย

**path ของ resource ผิด** — เช่นพิมพ์ `resource/` แทน `resources/` Robot จะแจ้ง error ตอนอ่านไฟล์ แต่ **ยังรันต่อ** แล้ว test ทุกตัว fail เพราะหา keyword ไม่เจอ:

```
[ ERROR ] Error in file '...\login.robot' on line 3: Resource file 'resource\login_page.resource' does not exist.
Customer Can Log In                                                   | FAIL |
No keyword with name 'Open Test Browser' found.
```

เมื่อเห็น `No keyword with name ... found` ให้เลื่อนขึ้นไปดูบรรทัด `[ ERROR ]` ด้านบนสุดของผลการรันก่อนเสมอ ต้นเหตุมักอยู่ที่นั่น

**ใส่ test ใน resource file** — Robot ปฏิเสธทั้งไฟล์:

```
Resource file with 'Test Cases' section is invalid.
```

**อื่น ๆ:**

- **คิดว่า path นับจากโฟลเดอร์ที่สั่งรัน** — ถ้าย้ายไปรันจากโฟลเดอร์อื่น path ที่ถูกต้องจะยังถูกอยู่ เพราะนับจากตำแหน่งของไฟล์ที่ import
- **import วนกัน** (A import B, B import A) — Robot จัดการได้ แต่เป็นสัญญาณว่าแบ่งหน้าที่ไม่ชัด ไฟล์ของหน้าควร import ไฟล์กลาง ไม่ใช่กลับกัน

## ✅ ตรวจตัวเอง

- [ ] รันได้ `3 tests, 3 passed, 0 failed` เหมือนบท 04
- [ ] `login.robot` ไม่มีบรรทัด `Library` และไม่มี locator
- [ ] ลองพิมพ์ path ผิดแล้วเห็น `[ ERROR ] ... does not exist.` จากนั้นแก้กลับ
- [ ] `robot --dryrun --outputdir results login.robot` ได้ `3 tests, 3 passed, 0 failed` โดยไม่มี browser เปิดขึ้นมา

## แบบฝึก

ShopLab มีปุ่ม logout ที่ locator `data-testid=nav-logout` และเมื่อ logout แล้วจะกลับไปหน้า `/login` เพิ่ม keyword `Log Out` ในไฟล์ที่เหมาะสม และ test `Customer Can Log Out` ใน `login.robot` (ใบ้: คิดก่อนว่า keyword นี้ควรอยู่ใน `common.resource` หรือ `login_page.resource` และทำไม)

<details><summary>แนวคำตอบ</summary>

ปุ่ม logout อยู่บนแถบเมนูที่ทุกหน้ามี แต่ในโปรเจกต์นี้มีแค่หน้า login ที่ใช้ จึงใส่ใน `login_page.resource` ไปก่อน เมื่อหน้าอื่นต้องใช้ค่อยย้ายไปไฟล์ของแถบเมนู (ไฟล์ที่ใช้ร่วมกันเกิดจากการใช้งานจริง ไม่ใช่จากการเดา)

```robotframework
*** Variables ***
${NAV_LOGOUT}       data-testid=nav-logout

*** Keywords ***
Log Out
    Click    ${NAV_LOGOUT}
    Get Url    ==    ${BASE_URL}/login
```

```robotframework
Customer Can Log Out
    Submit Credentials    customer    Passw0rd!
    Logged In User Should Be    customer
    Log Out
```

เทียบกับ keyword `Log Out` ใน `tests/robot/resources/pages/login_page.resource` ซึ่งมี comment อธิบายว่าทำไมใช้ `Get Url` แทนการรอ navigation

</details>

## สรุป

- resource file = keyword + ตัวแปรที่ใช้ร่วมกัน มี test ไม่ได้ · ใช้นามสกุล `.resource`
- path ใน `Resource` นับจากไฟล์ที่เขียนบรรทัดนั้น
- import library ที่ไฟล์กลางไฟล์เดียว · ไฟล์ของหน้า import ไฟล์กลาง · ไฟล์ test import ไฟล์ของหน้า
- path ผิด → `[ ERROR ]` ด้านบน + `No keyword with name` ทุก test
- `--dryrun` ก่อนรันจริงทุกครั้ง: จับ import, ชื่อ keyword และจำนวน argument ได้ในไม่กี่วินาที แต่จับ locator ผิดไม่ได้

## 📖 อ่านต่อในคู่มือช่าง

- [คู่มือช่าง บท 16 · Suite, Library, Resource และ Variable file](../site/handbook/robot-framework-handbook.html#c16) — กติกาการ import ทั้ง 3 แบบในที่เดียว
- [คู่มือช่าง บท 14 · ตรวจงานก่อน Commit และวิธี Debug](../site/handbook/robot-framework-handbook.html#c14) — ตาราง "ตรวจอะไร / จับอะไรไม่ได้" ของ `--dryrun` ซึ่งละเอียดกว่าบทนี้ (เช่น keyword ในบล็อก `TRY`/`EXCEPT`)
- [Field Manual หัวข้อ 5 · เขียนครั้งแรก — ทำอะไรก่อน ทำอะไรหลัง](../site/handbook/robot-framework-field-manual.html#s5) — วงจร 7 ขั้นที่ให้วน dry run ให้มากที่สุดก่อนรันจริง

> ตัวอย่างในคู่มือช่างใช้ SeleniumLibrary และระบบสมมติ CoreApp ส่วนคอร์สนี้ใช้ Browser library กับ ShopLab หลักการเหมือนกัน แต่ชื่อ keyword ต่างกัน (เช่น `Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) Field Manual หัวข้อ 8 อธิบายว่าทั้งสองเป็นชั้นคุม browser ของ Robot คนละตัว (Selenium กับ Playwright)

[← บท 04](04-more-tests-keywords-tags.md) · [บท 06 →](06-folders-and-init-file.md)

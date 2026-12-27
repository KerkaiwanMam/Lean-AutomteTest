# 04 · เพิ่ม test, ย้ายขั้นตอนเป็น keyword, ติด tag

> ⏱ 60 นาที · เพิ่ม test กรณีรหัสผิดและบัญชีถูกล็อก เห็นโค้ดซ้ำ แล้วย้ายขั้นตอนที่ซ้ำไปเป็น keyword ที่มีชื่อเป็นภาษาธุรกิจ ติด tag แล้วเลือกรันเฉพาะบาง test · เฉลย: `tests/robot-step-by-step/step04/`

## เป้าหมาย

1. ย้ายขั้นตอนที่ซ้ำกันไปเป็น keyword ใน `*** Keywords ***` และตั้งชื่อ keyword ให้อ่านเหมือน test case แบบ manual
2. ย้าย locator ไปเป็นตัวแปร เพื่อให้แก้ที่เดียว
3. ใช้ `Test Tags`, `[Tags]`, `--include`, `--exclude` และ `--test`

## ทำไมต้องรู้เรื่องนี้

ถ้าเขียน test กรณีรหัสผิดแบบเดียวกับบท 03 ตรง ๆ จะได้แบบนี้:

```robotframework
Wrong Password Is Rejected
    Fill Text    id=username    customer
    Fill Secret    id=password    $WRONG_PASSWORD
    Click    data-testid=login-button
    Get Text    data-testid=login-error    ==    Invalid username or password
```

3 บรรทัดแรกเหมือน test login สำเร็จทุกตัวอักษร พอมี 3 test ก็ซ้ำ 3 ที่ ถ้าวันหนึ่งปุ่ม login เปลี่ยน `data-testid` ต้องแก้ 3 ที่ และคนอ่าน test ต้องอ่าน `Fill Text`/`Click` ทุกบรรทัดกว่าจะรู้ว่า test นี้ "ทดสอบอะไร"

## ขั้นที่ 1 — ย้าย locator เป็นตัวแปร

```robotframework
*** Variables ***
${BASE_URL}         http://localhost:3000
${USERNAME_FIELD}   id=username
${PASSWORD_FIELD}   id=password
${LOGIN_BUTTON}     data-testid=login-button
${LOGIN_ERROR}      data-testid=login-error
${NAV_USERNAME}     data-testid=nav-username
```

ตั้งชื่อตัวแปรตาม **ความหมาย** (`LOGIN_BUTTON`) ไม่ใช่ตามค่า (`DATA_TESTID_1`) เพราะค่าเปลี่ยนได้ ความหมายไม่เปลี่ยน

## ขั้นที่ 2 — ย้ายขั้นตอนที่ซ้ำเป็น keyword

ถามตัวเองว่า "ขั้นตอนนี้ในภาษาคนเรียกว่าอะไร" แล้วใช้คำตอบเป็นชื่อ keyword:

| ขั้นตอนใน test | ภาษาคน → ชื่อ keyword |
|---|---|
| `Fill Text` + `Fill Secret` + `Click` | กรอกชื่อและรหัสแล้วกดเข้าระบบ → `Submit Credentials` |
| `Get Text` ชื่อบนเมนู | ผู้ใช้ที่เข้าระบบอยู่ต้องเป็น ... → `Logged In User Should Be` |
| `Get Text` ข้อความ error + ยังอยู่หน้า login | เข้าระบบไม่ได้ พร้อมข้อความ ... → `Login Should Fail With` |

แบบแผนชื่อที่ทีมนิยม: keyword ที่ **ทำงาน** ขึ้นต้นด้วยคำกริยา (`Submit ...`, `Open ...`) keyword ที่ **ตรวจ** ลงท้ายด้วย `Should ...` หรือ `Should Be ...` คนอ่านจะรู้ทันทีว่าบรรทัดไหนคือการตรวจ

```robotframework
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

`Fill Secret    ${PASSWORD_FIELD}    $password` — `$password` คือ argument `${password}` ของ keyword นี้ เขียนแบบไม่มีวงเล็บปีกกาเหมือนบท 03

## ขั้นที่ 3 — ติด tag

tag คือป้ายที่ใช้จัดกลุ่มและเลือกรัน test มี 2 ระดับ:

- `Test Tags` ใน Settings ติดให้ **ทุก** test ในไฟล์ (ในที่นี้ `login`)
- `[Tags]` ในแต่ละ test ติดเพิ่มเฉพาะ test นั้น (`smoke`, `negative`)

> 💡 ไฟล์เก่าบางโปรเจกต์ใช้ `Force Tags` และ `Default Tags` User Guide §2.2.6 บอกว่า `Force Tags` คือชื่อเดิมของ `Test Tags` และทั้งสองตัวถือว่าเลิกแนะนำแล้ว (deprecated) เขียนใหม่ให้ใช้ `Test Tags`

## ขั้นที่ 4 — ไฟล์เต็ม

ไฟล์ `tests/robot-step-by-step/step04/login.robot`

```robotframework
*** Settings ***
Documentation       Login tests ทั้งหมดอยู่ในไฟล์เดียว: ยังไม่แยกไฟล์
Library             Browser
Suite Setup         New Browser    chromium    headless=True    channel=chrome
Suite Teardown      Close Browser
Test Setup          New Page    ${BASE_URL}/login
Test Teardown       Close Context
Test Tags           login


*** Variables ***
${BASE_URL}         http://localhost:3000
${USERNAME_FIELD}   id=username
${PASSWORD_FIELD}   id=password
${LOGIN_BUTTON}     data-testid=login-button
${LOGIN_ERROR}      data-testid=login-error
${NAV_USERNAME}     data-testid=nav-username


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

ตอนนี้ test แต่ละตัวมี 2 บรรทัด และอ่านออกโดยไม่ต้องรู้จัก Browser library เลย: "ส่งชื่อ `locked` กับรหัส แล้วต้องเข้าระบบไม่ได้พร้อมข้อความบัญชีถูกล็อก" นี่คือสิ่งที่เรียกว่า **keyword-driven** (M11 §1)

ข้อความ error ที่ test คาดไว้ (`Invalid username or password`, `Account is locked. Please contact support.`) ตรงกับชุด test อ้างอิง `tests/robot/tests/ui/01_login.robot` และพฤติกรรมของ ShopLab ตาม `practice-app/REQUIREMENTS.md`

## ขั้นที่ 5 — รันและเลือกรัน

```powershell
robot --outputdir results login.robot
```

```
Customer Can Log In                                                   | PASS |
Wrong Password Is Rejected                                            | PASS |
Locked Account Is Rejected                                            | PASS |
Login :: Login tests ทั้งหมดอยู่ในไฟล์เดียว: ยังไม่แยกไฟล์            | PASS |
3 tests, 3 passed, 0 failed
```

บรรทัดสรุปของ suite แสดง `Documentation` ต่อท้ายชื่อหลัง `::`

เลือกรันเฉพาะบางส่วน:

```powershell
robot --outputdir results --include smoke login.robot                       # เฉพาะ test ที่ติด smoke → 1 test
robot --outputdir results --exclude negative login.robot                    # ทุกตัวยกเว้น negative → 1 test
robot --outputdir results --test "locked account is rejected" login.robot   # ตามชื่อ ไม่สนตัวพิมพ์เล็กใหญ่ → 1 test
```

ถ้า `--include` tag ที่ไม่มี test ไหนติด Robot จะไม่รันอะไรเลยและคืน return code 252:

```
[ ERROR ] Suite 'Login' contains no tests matching tag 'nosuchtag'.
```

## ผิดบ่อย

- **ตั้งชื่อ keyword ซ้ำกับ keyword ของ library** เช่นสร้าง keyword ชื่อ `Click` — keyword ในไฟล์ test จะถูกเลือกก่อนของ library ทำให้งงว่าทำไม `Click` ทำงานแปลก ตั้งชื่อตามงานธุรกิจแทน
- **ใส่ locator ใน test case** — ถ้ายังเห็น `id=` หรือ `data-testid=` ในส่วน `*** Test Cases ***` แปลว่ายังย้ายไม่หมด
- **keyword ที่ทำหลายเรื่องเกินไป** เช่น `Login And Check Cart And Logout` — ใช้ซ้ำไม่ได้ และเมื่อ fail ไม่รู้ว่าพังตรงไหน แยกเป็น keyword ละเรื่อง

## ✅ ตรวจตัวเอง

- [ ] รันได้ `3 tests, 3 passed, 0 failed`
- [ ] ในส่วน `*** Test Cases ***` ไม่มี locator และไม่มีชื่อ keyword ของ Browser library เลย
- [ ] `--include smoke` รันได้ 1 test และ `--include nosuchtag` ได้ return code 252

## แบบฝึก

เพิ่ม test `Empty Username Is Rejected` ที่ส่งชื่อว่างกับรหัสใด ๆ แล้วตรวจว่ายังอยู่หน้า login ติด tag `negative` (ใบ้: ชื่อว่างเขียนด้วยตัวแปรในตัว `${EMPTY}` และให้ดูว่าหน้าแสดงอะไรด้วย `headless=False` ก่อนเขียนการตรวจ)

<details><summary>แนวคำตอบ</summary>

```robotframework
Empty Username Is Rejected
    [Tags]    negative
    Submit Credentials    ${EMPTY}    Passw0rd!
    Get Url    contains    /login
```

ถ้าหน้าแสดงข้อความ error ด้วย ให้เพิ่มการตรวจข้อความที่เห็นจริง อย่าเดาข้อความ

</details>

## สรุป

- โค้ดที่ซ้ำ → keyword ที่ตั้งชื่อเป็นภาษาธุรกิจ · locator ที่ซ้ำ → ตัวแปรที่ตั้งชื่อตามความหมาย
- test ที่ดีอ่านได้โดยไม่ต้องรู้ library: 2–5 บรรทัด ไม่มี locator
- `Test Tags` ติดทั้งไฟล์ · `[Tags]` ติดราย test · เลือกรันด้วย `--include`, `--exclude`, `--test`

ไฟล์นี้ยาว 51 บรรทัดแล้วทั้งที่มีแค่หน้า login ลองนึกถึงหน้า catalog, cart, checkout ที่จะตามมา บทต่อไปจะแยกไฟล์

## 📖 อ่านต่อในคู่มือช่าง

- [คู่มือช่าง บท 7 · Setup, Teardown และ Tag](../site/handbook/robot-framework-handbook.html#c7) — ระดับของ setup/teardown และการใช้ tag เป็น "ที่อยู่" ของเคส (`screen:<ชื่อ>`)
- [คู่มือช่าง บท 13 · ข้อความ Error และหลักฐาน](../site/handbook/robot-framework-handbook.html#c13) — สูตรข้อความ fail 3 ส่วน (อะไรพัง · หลักฐาน · เช็กอะไรต่อ)
- [Field Manual หัวข้อ 1 · หลักการเขียน Robot 7 ข้อ](../site/handbook/robot-framework-field-manual.html#s1) — ตัวอย่าง test ที่ "เครื่องเข้าใจ คนไม่เข้าใจ" เทียบกับแบบที่อ่านรู้เรื่อง

> ตัวอย่างในคู่มือช่างใช้ SeleniumLibrary และระบบสมมติ CoreApp ส่วนคอร์สนี้ใช้ Browser library กับ ShopLab หลักการเหมือนกัน แต่ชื่อ keyword ต่างกัน (เช่น `Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) Field Manual หัวข้อ 8 อธิบายว่าทั้งสองเป็นชั้นคุม browser ของ Robot คนละตัว (Selenium กับ Playwright)

[← บท 03](03-first-shoplab-test.md) · [บท 05 →](05-split-into-resource-files.md)

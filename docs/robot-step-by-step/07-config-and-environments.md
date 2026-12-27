# 07 · ค่าตั้งตามสภาพแวดล้อม

> ⏱ 75 นาที · ย้าย URL, การตั้งค่า browser และบัญชีทดสอบออกจากไฟล์ `.robot` ไปไว้ใน variable file ภาษา Python ที่อ่าน environment variable ได้ แล้วเก็บตัวเลือกการรันของเครื่องตัวเองและของ CI ไว้ใน argument file · เฉลย: `tests/robot-step-by-step/step07/`

## เป้าหมาย

1. สร้าง variable file `variables.py` และ import ด้วย `Variables`
2. เปลี่ยนค่าตอนรันได้ 2 ทาง: environment variable และ `--variable` และบอกได้ว่าทางไหนชนะ
3. ใช้ argument file (`--argumentfile`) แทนการพิมพ์ตัวเลือกยาว ๆ ซ้ำ

## ทำไมต้องรู้เรื่องนี้

test ชุดเดียวกันต้องรันได้หลายที่: เครื่องตัวเอง (อยากเห็นหน้าต่าง browser), CI (ไม่มีหน้าจอ), เครื่อง staging (URL อื่น) ถ้าค่าเหล่านี้ฝังอยู่ใน `.robot` ทุกครั้งที่ย้ายที่รันต้องแก้ไฟล์ ซึ่งลืมแก้กลับได้ง่าย และรหัสผ่านที่ฝังในไฟล์จะติดไปกับ Git

หลักคือ: **ไฟล์ `.robot` บอกว่าทดสอบอะไร ค่าที่เปลี่ยนตามที่รันมาจากข้างนอก**

## ขั้นที่ 1 — variable file

ไฟล์ Python ธรรมดาที่ทุกชื่อระดับบนสุด (ที่ไม่ขึ้นต้นด้วย `_`) กลายเป็นตัวแปรของ Robot (User Guide §2.8.2)

ไฟล์ `tests/robot-step-by-step/step07/resources/variables.py`

```python
"""ค่าที่เปลี่ยนตามเครื่อง/สภาพแวดล้อม อ่านจาก environment variable และมีค่า default สำหรับเครื่องตัวเอง"""
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")
HEADLESS = os.getenv("HEADLESS", "True").lower() != "false"
BROWSER_CHANNEL = os.getenv("BROWSER_CHANNEL", "chrome")

# บัญชีฝึกของ ShopLab (ข้อมูล seed) งานจริงให้อ่านรหัสผ่านจาก environment variable หรือ vault เท่านั้น
CUSTOMER = {"username": "customer", "password": os.getenv("CUSTOMER_PASS", "Passw0rd!")}
LOCKED = {"username": "locked", "password": os.getenv("LOCKED_PASS", "Passw0rd!")}
```

- `os.getenv("BASE_URL", "http://localhost:3000")` = ถ้ามี environment variable ชื่อ `BASE_URL` ใช้ค่านั้น ถ้าไม่มีใช้ค่าหลัง
- `HEADLESS` เป็น `True`/`False` จริง (ไม่ใช่ข้อความ) เพราะคำนวณใน Python
- `CUSTOMER` เป็น dictionary ใน Robot อ่านด้วย `${CUSTOMER}[username]` เหมือนบท 02
- ทำไมใช้ Python แทน `*** Variables ***`: ส่วน Variables ก็อ่าน environment variable พร้อมค่าเริ่มต้นได้ เช่น `${BASE_URL}    %{BASE_URL=http://localhost:3000}` แต่เมื่อต้องมีตรรกะ เช่นแปลงข้อความเป็นค่าจริง/เท็จ หรือรวมหลายค่าเป็น dictionary การเขียนใน Python อ่านง่ายกว่าและทดสอบแยกได้ (โปรเจกต์อ้างอิงใช้แบบเดียวกัน: `tests/robot/resources/variables.py`)

## ขั้นที่ 2 — ให้ไฟล์กลางใช้ค่าจาก variables.py

ไฟล์ `tests/robot-step-by-step/step07/resources/common.resource`

```robotframework
*** Settings ***
Documentation       สิ่งที่ทุก suite ใช้ร่วมกัน: import Browser ที่เดียว, ค่าตั้งจาก variables.py, เปิด browser
Library             Browser
Variables           variables.py


*** Keywords ***
Open Test Browser
    New Browser    chromium    headless=${HEADLESS}    channel=${BROWSER_CHANNEL}

Open Page
    [Arguments]    ${path}=/
    New Page    ${BASE_URL}${path}
```

- section `*** Variables ***` ที่มี `${BASE_URL}` หายไป เพราะตอนนี้มาจาก `variables.py`
- `Variables    variables.py` ใช้ path แบบเดียวกับ `Resource`: นับจากโฟลเดอร์ของไฟล์นี้
- ไฟล์อื่นไม่ต้องแก้ เพราะทุกไฟล์ import `common.resource` อยู่แล้ว (นี่คือผลดีของการมีไฟล์กลางจากบท 05)

## ขั้นที่ 3 — test ใช้บัญชีจากตัวแปร

ไฟล์ `tests/robot-step-by-step/step07/tests/01__login.robot`

```robotframework
*** Settings ***
Resource            ../resources/pages/login_page.resource
Test Setup          Open Page    /login
Test Tags           login


*** Test Cases ***
Customer Can Log In
    [Tags]    smoke
    Submit Credentials    ${CUSTOMER}[username]    ${CUSTOMER}[password]
    Logged In User Should Be    ${CUSTOMER}[username]

Wrong Password Is Rejected
    [Tags]    negative
    Submit Credentials    ${CUSTOMER}[username]    wrong-password
    Login Should Fail With    Invalid username or password

Locked Account Is Rejected
    [Tags]    negative
    Submit Credentials    ${LOCKED}[username]    ${LOCKED}[password]
    Login Should Fail With    Account is locked. Please contact support.
```

`wrong-password` ยังเขียนตรง ๆ ได้ เพราะเป็นข้อมูลทดสอบที่ตั้งใจให้ผิด ไม่ใช่ความลับ

## ขั้นที่ 4 — เปลี่ยนค่าตอนรัน 2 ทาง

**ทาง 1: environment variable** (เหมาะกับ CI และความลับ) ใน PowerShell:

```powershell
$env:BASE_URL = "http://localhost:3999"
robot --outputdir results --include smoke tests
Remove-Item Env:BASE_URL
```

ที่ port 3999 ไม่มีอะไรทำงานอยู่ test จึง fail ตั้งแต่เปิดหน้า เป็นหลักฐานว่าค่าถูกเปลี่ยนจริง:

```
Customer Can Log In                                                   | FAIL |
Setup failed:
Error: page.goto: net::ERR_CONNECTION_REFUSED at http://localhost:3999/login
```

**ทาง 2: `--variable`** (เหมาะกับการลองครั้งเดียวบนเครื่องตัวเอง):

```powershell
robot --outputdir results --variable HEADLESS:False tests
```

ครั้งนี้จะเห็นหน้าต่าง Chrome เปิดขึ้นมา

**ถ้าใช้ทั้งสองทางพร้อมกัน `--variable` ชนะ** ลองตั้ง `$env:BASE_URL` เป็น port ผิดแล้วรันด้วย `--variable BASE_URL:http://localhost:3000` test จะผ่าน เพราะตามลำดับใน User Guide §2.6.5 ค่าจาก command line สูงกว่าค่าจาก variable file (ส่วน environment variable ในตัวอย่างนี้เป็นแค่วิธีที่ `variables.py` ใช้เลือกค่าของตัวเอง)

```
ค่าที่สร้างระหว่างรัน (VAR, RETURN)
  > --variable บน command line
    > --variablefile บน command line
      > *** Variables *** ในไฟล์ test
        > resource / variable file ที่ import  (ไฟล์ที่ import ก่อนชนะ)
```

## ขั้นที่ 5 — argument file

พอตัวเลือกเริ่มยาว ให้เก็บใน argument file: ไฟล์ข้อความที่มีตัวเลือกบรรทัดละ 1 ตัว บรรทัดที่ขึ้นต้นด้วย `#` เป็น comment (User Guide §3.1.4)

ไฟล์ `tests/robot-step-by-step/step07/args/local.args`

```
# รันบนเครื่องตัวเอง: robot --argumentfile args/local.args tests
--outputdir results
--variable HEADLESS:False
```

ไฟล์ `tests/robot-step-by-step/step07/args/ci.args`

```
# รันบน CI: robot --argumentfile args/ci.args tests
--outputdir results
--variable HEADLESS:True
--exclude wip
--xunit xunit.xml
```

```powershell
robot --argumentfile args/ci.args tests
```

```
6 tests, 6 passed, 0 failed
...
XUnit:   ...\results\xunit.xml
```

- `--exclude wip` กัน test ที่ติด tag `wip` (กำลังเขียน) ออกจาก CI
- `--xunit xunit.xml` สร้างผลแบบ xUnit ให้ระบบ CI แสดงผลได้ (ไฟล์อยู่ใน `--outputdir`)
- ใช้คู่กับตัวเลือกอื่นได้ เช่น `robot --argumentfile args/local.args --include smoke tests`
- argument file ไม่ใช่ที่เก็บความลับ ไฟล์นี้เข้า Git

## ผิดบ่อย

- **ตั้ง environment variable แล้วลืมลบ** — PowerShell เก็บค่าไว้จนปิดหน้าต่าง รอบถัดไป test จะไปยิง URL ผิดโดยไม่รู้ตัว ใช้ `Remove-Item Env:ชื่อ` หรือเปิดหน้าต่างใหม่
- **`HEADLESS:false` แล้วยังไม่เห็นหน้าต่าง** — ค่าที่ส่งด้วย `--variable` เป็นข้อความ `false` แต่ argument `headless` ของ `New Browser` ประกาศชนิดเป็น bool ไว้ Robot จึงแปลงข้อความ `false` เป็นค่าเท็จให้ (ทดสอบแล้วกับ keyword ที่รับ `bool`) ถ้ายังไม่เห็นให้ดูว่ารันผ่าน `args/ci.args` ที่ตั้ง `HEADLESS:True` ไว้หรือเปล่า
- **ใส่ชื่อตัวแปรผิดใน `--variable`** — Robot ไม่เตือน (ทดสอบแล้วกับ `--variable NO_SUCH_VAR:1`) มันแค่สร้างตัวแปรใหม่ที่ไม่มีใครใช้ ถ้าผลไม่เปลี่ยนให้ตรวจการสะกด
- **commit รหัสผ่านจริงใน `variables.py`** — ค่าเริ่มต้นในไฟล์มีได้เฉพาะบัญชีฝึกเท่านั้น

## ✅ ตรวจตัวเอง

- [ ] `robot --argumentfile args/ci.args tests` ได้ 6 test ผ่าน และมี `results/xunit.xml`
- [ ] ตั้ง `$env:BASE_URL` เป็น port ผิดแล้ว fail ด้วย `ERR_CONNECTION_REFUSED` · เพิ่ม `--variable BASE_URL:http://localhost:3000` แล้วผ่าน
- [ ] `Get-ChildItem tests -Recurse | Select-String Passw0rd` ไม่เจออะไรในโฟลเดอร์ `tests/`

## แบบฝึก

เพิ่มไฟล์ `args/staging.args` สำหรับรันกับเครื่อง staging ที่ URL `http://staging.shoplab.test` (สมมติ) โดยรันเฉพาะ `smoke` และเก็บผลใน `results/staging` แล้วลองรันเพื่อดูว่า fail ด้วยข้อความอะไร (เครื่องนี้ไม่มีอยู่จริง)

<details><summary>แนวคำตอบ</summary>

```
# รันกับ staging: robot --argumentfile args/staging.args tests
--outputdir results/staging
--variable BASE_URL:http://staging.shoplab.test
--include smoke
```

test จะ fail ตอนเปิดหน้า เพราะหาชื่อเครื่องไม่เจอ ข้อความจะต่างจาก `ERR_CONNECTION_REFUSED` (มักเป็น error เรื่องชื่อเครื่อง) ให้อ่านใน console หรือ `log.html`

</details>

## สรุป

- ค่าที่เปลี่ยนตามที่รัน → `variables.py` ที่อ่าน environment variable และมีค่าเริ่มต้นสำหรับเครื่องตัวเอง
- `--variable` ชนะค่าจาก variable file · environment variable เหมาะกับ CI และความลับ
- ตัวเลือกการรันของแต่ละที่ → argument file ใน `args/`

## 📖 อ่านต่อในคู่มือช่าง

- [คู่มือช่าง บท 4 · ตัวแปร: 4 เครื่องหมาย และ 4 ระดับ](../site/handbook/robot-framework-handbook.html#c4) — `%{ชื่อ}` environment variable และลำดับว่าค่าไหนชนะเมื่อชื่อซ้ำกัน
- [คู่มือช่าง บท 18 · การรันและจัดการผลลัพธ์ขั้นสูง](../site/handbook/robot-framework-handbook.html#c18) — argument file และตัวเลือกการรันอื่น ๆ
- [คู่มือช่าง บท 22 · Jenkins: ตรวจทุก push และรันเก็บหลักฐานบนเครื่อง tester](../site/handbook/robot-framework-handbook.html#c22) — รันชุดทดสอบจาก pipeline ซึ่งเป็นจุดที่ `args/ci.args` จะถูกใช้

> ตัวอย่างในคู่มือช่างใช้ SeleniumLibrary และระบบสมมติ CoreApp ส่วนคอร์สนี้ใช้ Browser library กับ ShopLab หลักการเหมือนกัน แต่ชื่อ keyword ต่างกัน (เช่น `Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) Field Manual หัวข้อ 8 อธิบายว่าทั้งสองเป็นชั้นคุม browser ของ Robot คนละตัว (Selenium กับ Playwright)

[← บท 06](06-folders-and-init-file.md) · [บท 08 →](08-python-library-and-data-driven.md)

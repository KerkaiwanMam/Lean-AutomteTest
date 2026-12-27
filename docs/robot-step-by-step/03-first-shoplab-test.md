# 03 · Test แรกบน ShopLab

> ⏱ 60 นาที · เปิด browser ด้วย Browser library เข้าหน้า login ของ ShopLab กรอกชื่อและรหัสผ่าน แล้วตรวจว่าเข้าระบบได้ ทั้งหมดในไฟล์เดียว · เฉลย: `tests/robot-step-by-step/step03/`

## เป้าหมาย

1. import library ด้วย `Library` ใน `*** Settings ***`
2. ใช้ keyword หลักของ Browser library: `New Browser`, `New Page`, `Fill Text`, `Fill Secret`, `Click`, `Get Text`
3. ใช้ `Suite Setup`, `Suite Teardown`, `Test Setup`, `Test Teardown` และบอกได้ว่าแต่ละตัวทำงานเมื่อไร

## ทำไมต้องรู้เรื่องนี้

BuiltIn ในบท 01–02 ตรวจได้แค่ข้อความและตัวเลข การทดสอบเว็บต้องใช้ library ที่ควบคุม browser ได้ คอร์สนี้ใช้ **Browser library** ซึ่งข้างในใช้ Playwright จึงรอให้ element พร้อมก่อนคลิกเอง และ keyword ที่ขึ้นต้นด้วย `Get` ตรวจค่าแบบลองซ้ำจนตรงหรือหมดเวลาได้ (ดู M11 §5)

## ขั้นที่ 1 — section Settings

ไฟล์ test ที่ใช้ library อื่นนอกจาก BuiltIn ต้องประกาศใน `*** Settings ***` สร้าง `login.robot`:

```robotframework
*** Settings ***
Library             Browser
Suite Setup         New Browser    chromium    headless=True    channel=chrome
Suite Teardown      Close Browser
Test Setup          New Page    http://localhost:3000/login
Test Teardown       Close Context
```

| setting | ทำงานเมื่อไร | ในไฟล์นี้ทำอะไร |
|---|---|---|
| `Suite Setup` | ครั้งเดียว ก่อน test แรกของไฟล์ | เปิด browser |
| `Test Setup` | ก่อน **ทุก** test | เปิดหน้า `/login` ใหม่ |
| `Test Teardown` | หลัง **ทุก** test แม้ test นั้น fail | ปิด context (cookie, session ของ test นั้น) |
| `Suite Teardown` | ครั้งเดียว หลัง test สุดท้าย | ปิด browser |

อ่าน argument ของ `New Browser`:

- `chromium` คือชนิด browser ของ Playwright
- `headless=True` ไม่แสดงหน้าต่าง (เร็วกว่า เหมาะกับ CI) เปลี่ยนเป็น `False` เมื่ออยากดูว่ามันคลิกอะไร
- `channel=chrome` ใช้ Google Chrome ที่ติดตั้งในเครื่อง เพราะตอนเตรียมเครื่องเราสั่ง `rfbrowser init --skip-browsers` (ไม่ได้โหลด browser ของ Playwright) ถ้าไม่ใส่ จะเจอ error ในกล่อง "ผิดบ่อย" ด้านล่าง

**ทำไมเปิดหน้าใหม่ทุก test:** ถ้า test แรก login ค้างไว้ test ที่สองจะเริ่มในสภาพ "login แล้ว" ผลของ test จะขึ้นกับลำดับการรัน `New Page` ใน Test Setup + `Close Context` ใน Test Teardown ทำให้ทุก test เริ่มจากสภาพเดียวกัน

## ขั้นที่ 2 — หา locator

เปิด `http://localhost:3000/login` ใน Chrome กด F12 แล้วคลิกขวาที่ช่องกรอกชื่อ → Inspect จะเห็นประมาณนี้:

```html
<input id="username" ...>
<input id="password" type="password" ...>
<button data-testid="login-button" ...>
```

Browser library รับ locator หลายแบบ ใน test นี้ใช้:

- `id=username` หา element ที่มี `id="username"`
- `data-testid=login-button` หา element ที่มี attribute `data-testid="login-button"` ซึ่งนักพัฒนาใส่ไว้ให้ test โดยเฉพาะ จึงไม่เปลี่ยนเมื่อหน้าตาเว็บเปลี่ยน (เรื่องการเลือก locator ที่ทนทานอยู่ใน M07 และ [Locator cheat sheet](../cheatsheets/locator-cheatsheet.md))

## ขั้นที่ 3 — เขียน test

ไฟล์ `tests/robot-step-by-step/step03/login.robot`

```robotframework
*** Settings ***
Library             Browser
Suite Setup         New Browser    chromium    headless=True    channel=chrome
Suite Teardown      Close Browser
Test Setup          New Page    http://localhost:3000/login
Test Teardown       Close Context


*** Test Cases ***
Customer Can Log In
    Fill Text    id=username    customer
    Fill Secret    id=password    $PASSWORD
    Click    data-testid=login-button
    Get Text    data-testid=nav-username    contains    customer


*** Variables ***
${PASSWORD}         Passw0rd!
```

ทีละบรรทัด:

1. `Fill Text` พิมพ์ `customer` ลงช่อง username
2. `Fill Secret` พิมพ์รหัสผ่าน **โดยไม่บันทึกค่าลง log ของ Robot** สังเกตว่าเขียน `$PASSWORD` (ไม่มีวงเล็บปีกกา) เพื่อส่ง "ชื่อตัวแปร" ให้ keyword ไปอ่านค่าเอง ถ้าเขียน `${PASSWORD}` ค่าจริงจะถูกแทนลงไปก่อนเรียก keyword ซึ่ง Browser library 21 ไม่ยอมรับ (ดูกล่อง "ผิดบ่อย")
3. `Click` กดปุ่ม login
4. `Get Text    data-testid=nav-username    contains    customer` อ่านข้อความชื่อผู้ใช้บนแถบเมนู แล้ว **ตรวจ** ว่ามีคำว่า `customer` ถ้ายังไม่ขึ้น มันจะลองอ่านซ้ำจนหมดเวลา (ค่าเริ่มต้น 10 วินาที) แทนที่จะ fail ทันที

> ⚠️ `customer` / `Passw0rd!` เป็นบัญชีฝึกที่ ShopLab สร้างไว้ให้ (ข้อมูล seed) ในงานจริง **ห้าม** เขียนรหัสผ่านลงไฟล์ test บท 07 จะย้ายไปอ่านจาก environment variable

`*** Variables ***` อยู่ท้ายไฟล์ก็ได้ Robot อ่านทุก section ก่อนเริ่มรัน แต่ทีมส่วนใหญ่เรียงเป็น Settings → Variables → Test Cases → Keywords ซึ่งบทต่อไปจะเรียงแบบนั้น

## ขั้นที่ 4 — รัน

ตรวจว่า ShopLab เปิดอยู่ แล้วรัน:

```powershell
robot --outputdir results login.robot
```

```
==============================================================================
Login
==============================================================================
Customer Can Log In                                                   | PASS |
------------------------------------------------------------------------------
Login                                                                 | PASS |
1 test, 1 passed, 0 failed
==============================================================================
```

เปิด `results\log.html` ขยาย test แล้วดู keyword `Fill Secret` จะไม่เห็นรหัสผ่านใน log

ใน `results/` จะมีไฟล์เพิ่มจากบท 01 อีกไฟล์คือ `playwright-log.txt` ซึ่ง Browser library เขียนไว้ (log ฝั่ง Playwright ใช้ดูเมื่อ browser มีปัญหา)

อยากเห็น browser ทำงานจริง: เปลี่ยน `headless=True` เป็น `headless=False` แล้วรันอีกครั้ง

## ผิดบ่อย

**ไม่ใส่ `channel=chrome` บนเครื่องที่ข้ามการโหลด browser** — Browser library จะหา browser ของ Playwright ไม่เจอ:

```
Error: browserType.launch: Executable doesn't exist at ...\chrome-headless-shell.exe
║ Looks like Playwright was just installed or updated.       ║
║ Please run the following command to download new browsers: ║
```

ทางแก้มี 2 ทาง: ใส่ `channel=chrome` (ใช้ Chrome ในเครื่อง) หรือรัน `rfbrowser init` แบบไม่มี `--skip-browsers` เพื่อโหลด browser ของ Playwright (ไฟล์ใหญ่หลายร้อย MB)

**เขียน `${PASSWORD}` ใน `Fill Secret`** — keyword หยุดทันที:

```
ValueError: Direct assignment of values or variables as 'secret' is not allowed. Use special variable syntax ($var instead of ${var}) to prevent variable values from being spoiled.
```

ใช้ `$PASSWORD` (ตัวแปร Robot), `%PASSWORD` (environment variable) หรือชนิด `Secret` ของ Robot Framework 7.4+ ตามเอกสารของ keyword นี้ และระวังว่าถ้าเปิด debug log ของ Playwright รหัสผ่านจะโผล่ในนั้นเป็นข้อความธรรมดา

**อื่น ๆ:**

- **ShopLab ไม่ได้เปิด** — Test Setup จะ fail ด้วย `net::ERR_CONNECTION_REFUSED` และทุก test fail ทั้งไฟล์ (เห็นตัวอย่างจริงในบท 07)
- **locator ผิด** — `Fill Text` หรือ `Click` จะรอจนหมดเวลาแล้ว fail ด้วย `TimeoutError` เปิด `log.html` ดู screenshot ที่แนบตอน fail
- **ลืม Test Teardown** — test ที่สองอาจเริ่มในสภาพ login ค้าง ผลเปลี่ยนตามลำดับการรัน

## ✅ ตรวจตัวเอง

- [ ] `robot --outputdir results login.robot` ได้ `1 test, 1 passed, 0 failed`
- [ ] ใน `log.html` ไม่เห็นค่า `Passw0rd!` ที่ keyword `Fill Secret`
- [ ] เปลี่ยน `contains    customer` เป็น `contains    admin` แล้ว test fail หลังรอราว 10 วินาที (อธิบายได้ว่าทำไมไม่ fail ทันที)

## แบบฝึก

เพิ่ม test `Login Page Shows Login Button` ที่ไม่กรอกอะไรเลย แค่ตรวจว่าปุ่ม login แสดงอยู่ (ใบ้: `Get Element States` กับ `contains    visible`)

<details><summary>แนวคำตอบ</summary>

```robotframework
Login Page Shows Login Button
    Get Element States    data-testid=login-button    contains    visible
```

</details>

## สรุป

- `Library    Browser` นำ keyword ของ browser มาใช้ · setup/teardown ระดับ suite ทำครั้งเดียว ระดับ test ทำทุก test
- `Fill Secret` + `$ชื่อตัวแปร` ไม่ทิ้งรหัสผ่านใน log
- keyword `Get ...` ที่มีตัวเปรียบเทียบ (`==`, `contains`) ตรวจค่าแบบลองซ้ำจนหมดเวลา

## 📖 อ่านต่อในคู่มือช่าง

- [คู่มือช่าง บท 9 · Locator: เขียนยังไงให้ไม่พังทุกครั้งที่ UI ขยับ](../site/handbook/robot-framework-handbook.html#c9) — ลำดับการเลือก locator และเหตุผล
- [คู่มือช่าง บท 11 · การรอ: เรื่องเดียวที่ตัดสินว่าเทสจะเสถียรหรือไม่](../site/handbook/robot-framework-handbook.html#c11) — ควรรออะไร และเมื่อไรใช้ `Sleep` ได้ (ต้องเขียนเหตุผลกำกับ)
- [Field Manual หัวข้อ 2 · XPath — แกะเองให้เป็น](../site/handbook/robot-framework-field-manual.html#s2) — เมื่อหน้าเว็บไม่มี `data-testid` ให้ใช้

> ตัวอย่างในคู่มือช่างใช้ SeleniumLibrary และระบบสมมติ CoreApp ส่วนคอร์สนี้ใช้ Browser library กับ ShopLab หลักการเหมือนกัน แต่ชื่อ keyword ต่างกัน (เช่น `Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) Field Manual หัวข้อ 8 อธิบายว่าทั้งสองเป็นชั้นคุม browser ของ Robot คนละตัว (Selenium กับ Playwright)

[← บท 02](02-variables-and-keywords.md) · [บท 04 →](04-more-tests-keywords-tags.md)

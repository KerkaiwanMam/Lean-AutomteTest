# 02 · Variables และ keyword ของเราเอง

> ⏱ 60 นาที · เก็บค่าไว้ในตัวแปรแทนการพิมพ์ซ้ำ สร้าง keyword ของตัวเองที่รับ argument และคืนค่า แล้วเปลี่ยนค่าตัวแปรจาก command line โดยไม่แก้ไฟล์ · เฉลย: `tests/robot-step-by-step/step02/`

## เป้าหมาย

1. ประกาศตัวแปร 3 ชนิดใน `*** Variables ***`: scalar `${}`, list `@{}`, dictionary `&{}` และอ่านค่าแต่ละชนิด
2. สร้าง keyword ใน `*** Keywords ***` ที่มี `[Arguments]` และ `RETURN`
3. ใช้ `VAR` สร้างตัวแปรระหว่างรัน และใช้ `--variable` เปลี่ยนค่าตอนรัน

## ทำไมต้องรู้เรื่องนี้

ในบท 03 เราจะเขียน URL ของ ShopLab และชื่อปุ่มซ้ำหลายสิบที่ ถ้าวันหนึ่ง URL เปลี่ยน เราต้องแก้ทุกที่ ตัวแปรแก้ปัญหานี้: ประกาศครั้งเดียว ใช้ได้ทุกที่ ส่วน keyword ของเราเองทำให้ "ขั้นตอนที่ทำซ้ำ" มีชื่อเรียก ซึ่งเป็นหัวใจของ Robot Framework (keyword-driven)

## ขั้นที่ 1 — ประกาศตัวแปร

สร้างไฟล์ `variables_and_keywords.robot` เริ่มจาก section ตัวแปร:

```robotframework
*** Variables ***
${SHOP_NAME}        ShopLab
${DISCOUNT}         10
@{CATEGORIES}       books    electronics    home
&{CUSTOMER}         username=customer    city=Bangkok
```

| เครื่องหมาย | ชนิด | ค่าในตัวอย่าง |
|---|---|---|
| `${...}` | scalar: ค่าเดียว | `ShopLab` |
| `@{...}` | list: หลายค่าเรียงกัน | `books`, `electronics`, `home` |
| `&{...}` | dictionary: คู่ ชื่อ=ค่า | `username` → `customer`, `city` → `Bangkok` |

ชื่อตัวแปรระดับไฟล์นิยมเขียนตัวใหญ่ทั้งหมด เพื่อให้แยกออกจากตัวแปรท้องถิ่นใน keyword ได้ง่าย

## ขั้นที่ 2 — อ่านค่าตัวแปรใน test

เพิ่ม test 3 ตัวต่อจาก section ตัวแปร:

```robotframework
*** Test Cases ***
Scalar Variable
    Should Be Equal    ${SHOP_NAME}    ShopLab

List Variable
    Length Should Be    ${CATEGORIES}    3
    Should Be Equal    ${CATEGORIES}[0]    books

Dictionary Variable
    Should Be Equal    ${CUSTOMER}[city]    Bangkok
```

จุดที่มือใหม่สับสนที่สุด: **ตอนประกาศ** ใช้ `@{}` และ `&{}` แต่ **ตอนส่งทั้งก้อนเป็นค่าเดียว** ใช้ `${}` เช่น `${CATEGORIES}` (ทั้ง list) หรือ `${CATEGORIES}[0]` (ตัวแรก นับจาก 0) และ `${CUSTOMER}[city]` (ค่าของ key `city`) ส่วน `@{CATEGORIES}` ใช้เมื่อต้องการ **กระจาย** list ออกเป็นหลาย argument ซึ่งจะเจอในบท 08 ตอนวนลูป

## ขั้นที่ 3 — keyword ของเราเอง

เพิ่ม section keyword ท้ายไฟล์:

```robotframework
*** Keywords ***
Price After Discount
    [Arguments]    ${price}    ${percent}
    ${result}=    Evaluate    ${price} * (100 - ${percent}) / 100
    RETURN    ${result}
```

และ test ที่เรียกใช้:

```robotframework
Keyword With Arguments And Return Value
    ${price}=    Price After Discount    200    ${DISCOUNT}
    Should Be Equal As Numbers    ${price}    180
```

อ่านทีละบรรทัด:

1. `[Arguments]` ประกาศว่า keyword นี้รับ 2 ค่า ตามลำดับ: ค่าแรกเข้า `${price}` ค่าที่สองเข้า `${percent}`
2. `Evaluate` เป็น keyword ของ BuiltIn ที่ **คำนวณนิพจน์ Python** ตรงนี้แหละที่แก้ปัญหา "Robot ไม่คำนวณ" ในบท 01
3. `${result}=` หน้า keyword หมายถึง "เก็บค่าที่ keyword คืนมาไว้ในตัวแปรนี้"
4. `RETURN` ส่งค่ากลับไปให้คนเรียก ซึ่งเก็บไว้ใน `${price}=` ของ test

## ขั้นที่ 4 — ตัวแปรท้องถิ่นด้วย VAR

ตั้งแต่ Robot Framework 7.0 สร้างตัวแปรระหว่างรันได้ด้วย `VAR` (User Guide §2.6.3):

```robotframework
Local Variable With VAR
    VAR    ${greeting}    Hello ${CUSTOMER}[username]
    Should Be Equal    ${greeting}    Hello customer
```

ตัวแปรนี้มีอยู่แค่ใน test นี้ test อื่นมองไม่เห็น (ถ้าต้องการให้ทั้ง suite เห็นใช้ `scope=SUITE` ดู M11 §4)

## ขั้นที่ 5 — ไฟล์เต็มและการรัน

ไฟล์ `tests/robot-step-by-step/step02/variables_and_keywords.robot`

```robotframework
*** Variables ***
${SHOP_NAME}        ShopLab
${DISCOUNT}         10
@{CATEGORIES}       books    electronics    home
&{CUSTOMER}         username=customer    city=Bangkok


*** Test Cases ***
Scalar Variable
    Should Be Equal    ${SHOP_NAME}    ShopLab

List Variable
    Length Should Be    ${CATEGORIES}    3
    Should Be Equal    ${CATEGORIES}[0]    books

Dictionary Variable
    Should Be Equal    ${CUSTOMER}[city]    Bangkok

Keyword With Arguments And Return Value
    ${price}=    Price After Discount    200    ${DISCOUNT}
    Should Be Equal As Numbers    ${price}    180

Local Variable With VAR
    VAR    ${greeting}    Hello ${CUSTOMER}[username]
    Should Be Equal    ${greeting}    Hello customer


*** Keywords ***
Price After Discount
    [Arguments]    ${price}    ${percent}
    ${result}=    Evaluate    ${price} * (100 - ${percent}) / 100
    RETURN    ${result}
```

```powershell
robot --outputdir results variables_and_keywords.robot
```

ผลที่ควรเห็น: `5 tests, 5 passed, 0 failed`

## ขั้นที่ 6 — เปลี่ยนค่าจาก command line

```powershell
robot --outputdir results --variable DISCOUNT:50 variables_and_keywords.robot
```

```
Keyword With Arguments And Return Value                               | FAIL |
100.0 != 180.0
```

`--variable ชื่อ:ค่า` แทนที่ค่าใน `*** Variables ***` โดยไม่ต้องแก้ไฟล์ ส่วนลด 50% ของ 200 คือ 100 จึงไม่ตรงกับ 180 ที่ test คาดไว้ นี่คือหลักการเดียวกับที่บท 07 ใช้เปลี่ยน URL ระหว่างเครื่องตัวเองกับ CI

ลำดับความสำคัญตาม User Guide §2.6.5 (สูงไปต่ำ): ค่าที่สร้างระหว่างรัน (`VAR`, ค่าที่ keyword คืน) → `--variable` บน command line → `--variablefile` → `*** Variables ***` ในไฟล์ test → ไฟล์ resource/variable ที่ import

## ผิดบ่อย

- **ลืม `=` หรือเว้นวรรคระหว่าง `${price}=` กับ keyword ไม่พอ** — ต้องมีช่องว่าง 2 ช่องขึ้นไปหลัง `=` เหมือนทุกช่อง
- **ใช้ `@{CATEGORIES}[0]`** เพื่ออ่านตัวแรก — การอ่านค่าตัวเดียวใช้ `${CATEGORIES}[0]`
- **เรียก keyword ด้วยจำนวน argument ไม่ตรง** — Robot บอกจำนวนที่คาดไว้ใน error เช่น keyword ที่ต้องการ 2 ค่าแต่ส่งมา 1
- **สะกดชื่อ keyword ต่างไปเล็กน้อย** — Robot ไม่สนตัวพิมพ์เล็กใหญ่และช่องว่างในชื่อ keyword (`price after discount` ก็เรียกได้) แต่สนตัวอักษร ถ้าพิมพ์ผิดจะได้ `No keyword with name ... found.`

## ✅ ตรวจตัวเอง

- [ ] รันแล้วได้ `5 tests, 5 passed, 0 failed`
- [ ] รันด้วย `--variable DISCOUNT:50` แล้วได้ 1 test fail พร้อมข้อความ `100.0 != 180.0`
- [ ] อธิบายได้ว่าเมื่อไรใช้ `${CATEGORIES}` และเมื่อไรใช้ `@{CATEGORIES}`

## แบบฝึก

สร้าง keyword `Price With Vat` ที่รับราคาแล้วคืนราคารวมภาษี 7% และ test ที่ตรวจว่า 100 กลายเป็น 107 จากนั้นทำให้อัตราภาษีเป็นตัวแปร `${VAT_PERCENT}` แล้วลองเปลี่ยนด้วย `--variable`

<details><summary>แนวคำตอบ</summary>

```robotframework
*** Variables ***
${VAT_PERCENT}      7

*** Test Cases ***
Vat Is Added
    ${total}=    Price With Vat    100
    Should Be Equal As Numbers    ${total}    107

*** Keywords ***
Price With Vat
    [Arguments]    ${price}
    ${total}=    Evaluate    ${price} * (100 + ${VAT_PERCENT}) / 100
    RETURN    ${total}
```

อัตรา 7% เป็นตัวเลขตัวอย่างของแบบฝึกนี้ กฎราคาจริงของ ShopLab อยู่ใน `practice-app/REQUIREMENTS.md`

</details>

## สรุป

- `${}` ค่าเดียว · `@{}` ประกาศ/กระจาย list · `&{}` ประกาศ/กระจาย dictionary · อ่านค่าย่อยด้วย `${ชื่อ}[ตำแหน่งหรือ key]`
- keyword ของเราเอง = ชื่อ + `[Arguments]` + ขั้นตอน + `RETURN`
- `--variable` เปลี่ยนค่าตอนรันได้โดยไม่แก้ไฟล์

## 📖 อ่านต่อในคู่มือช่าง

- [คู่มือช่าง บท 4 · ตัวแปร: 4 เครื่องหมาย และ 4 ระดับ](../site/handbook/robot-framework-handbook.html#c4) — `$ @ & %`, ขอบเขตของตัวแปร และกับดัก `@{x}` กับ `${x}`
- [คู่มือช่าง บท 5 · เขียน Keyword ของตัวเอง](../site/handbook/robot-framework-handbook.html#c5) — ตั้งชื่อ keyword ให้อ่านเป็นภาษาธุรกิจ และ argument แบบมีค่าเริ่มต้น
- [Field Manual หัวข้อ 4 · ตัวแปรสำคัญ — ทุกตัวที่ต้องรู้จัก](../site/handbook/robot-framework-field-manual.html#s4) — ตัวแปรที่ Robot ให้มาฟรี เช่น `${CURDIR}` `${OUTPUT DIR}` `${/}`

> ตัวอย่างในคู่มือช่างใช้ SeleniumLibrary และระบบสมมติ CoreApp ส่วนคอร์สนี้ใช้ Browser library กับ ShopLab หลักการเหมือนกัน แต่ชื่อ keyword ต่างกัน (เช่น `Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) Field Manual หัวข้อ 8 อธิบายว่าทั้งสองเป็นชั้นคุม browser ของ Robot คนละตัว (Selenium กับ Playwright)

[← บท 01](01-first-test.md) · [บท 03 →](03-first-shoplab-test.md)

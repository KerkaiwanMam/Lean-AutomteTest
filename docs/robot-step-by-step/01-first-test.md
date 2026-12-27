# 01 · Test แรกและการอ่านผล

> ⏱ 45 นาที · เขียนไฟล์ `.robot` ไฟล์แรก รัน แล้วอ่านผลให้เป็นทั้ง 4 ที่: console, `report.html`, `log.html` และ return code · เฉลย: `tests/robot-step-by-step/step01/`

## เป้าหมาย

1. สร้างไฟล์ `.robot` ที่มี section `*** Test Cases ***` และรันด้วยคำสั่ง `robot`
2. อธิบายกฎ "ช่องว่างอย่างน้อย 2 ช่อง" และรู้ว่าถ้าเว้นช่องเดียวจะเจอ error อะไร
3. บอกได้ว่าไฟล์ผลลัพธ์ 3 ไฟล์ใช้ทำอะไร และ return code บอกอะไร

## ทำไมต้องเริ่มจากตรงนี้

Robot Framework ไม่ใช่ภาษาโปรแกรมแบบที่มีวงเล็บและเครื่องหมาย `;` มันอ่านไฟล์เป็น **ตาราง** แต่ละบรรทัดถูกตัดเป็น "ช่อง" (cell) ด้วยช่องว่าง ช่องแรกคือชื่อ keyword ช่องต่อ ๆ ไปคือ argument ทุกอย่างที่เราจะเขียนตลอดคอร์สใช้กฎนี้ ถ้าเข้าใจตั้งแต่บทแรก error ครึ่งหนึ่งที่มือใหม่เจอจะหายไป

```
Should Be Equal    ShopLab    ShopLab
└──── ช่อง 1 ────┘    └ ช่อง 2 ┘    └ ช่อง 3 ┘
   ชื่อ keyword        argument 1   argument 2
```

## ขั้นที่ 1 — สร้างไฟล์แรก

ใน `workspace/` สร้างไฟล์ชื่อ `hello.robot` แล้วพิมพ์ตามนี้ (เว้น **4 ช่อง** ระหว่างแต่ละช่อง และย่อหน้าบรรทัดใต้ชื่อ test ด้วย 4 ช่อง)

ไฟล์ `tests/robot-step-by-step/step01/hello.robot`

```robotframework
*** Test Cases ***
Text Should Match
    Log    สวัสดี Robot Framework
    Should Be Equal    ShopLab    ShopLab

Numbers Should Match
    Should Be Equal As Numbers    2    2.0

Text Should Contain A Word
    Should Contain    Welcome to ShopLab    ShopLab
```

อ่านทีละส่วน:

- `*** Test Cases ***` คือหัว section บอก Robot ว่าข้างล่างนี้เป็น test
- บรรทัดที่ **ไม่ย่อหน้า** คือชื่อ test (`Text Should Match`) ไฟล์นี้จึงมี 3 test
- บรรทัดที่ **ย่อหน้า** คือขั้นตอนของ test นั้น แต่ละบรรทัดเรียก keyword 1 ตัว
- `Log`, `Should Be Equal`, `Should Be Equal As Numbers`, `Should Contain` เป็น keyword ของ library ชื่อ **BuiltIn** ซึ่งมีให้ใช้เสมอโดยไม่ต้อง import
- keyword ที่ขึ้นต้นด้วย `Should` คือ **การตรวจ (assertion)** ถ้าค่าไม่ตรง test นั้นจะ FAIL ทันที

> 💡 ชื่อ test ใช้ภาษาอังกฤษตามแบบของโปรเจกต์ `tests/robot/` เพราะชื่อ test จะไปโผล่ใน report, ใน CI และในคำสั่ง `--test` ส่วนข้อความใน `Log` และ `Documentation` ใช้ภาษาไทยได้

## ขั้นที่ 2 — รัน

```powershell
robot --outputdir results hello.robot
```

ผลที่ควรเห็น (ตัดบรรทัด path ของไฟล์ผลลัพธ์ออก):

```
==============================================================================
Hello
==============================================================================
Text Should Match                                                     | PASS |
------------------------------------------------------------------------------
Numbers Should Match                                                  | PASS |
------------------------------------------------------------------------------
Text Should Contain A Word                                            | PASS |
------------------------------------------------------------------------------
Hello                                                                 | PASS |
3 tests, 3 passed, 0 failed
==============================================================================
```

สังเกต:

- ชื่อ **suite** คือ `Hello` ซึ่ง Robot สร้างจากชื่อไฟล์ `hello.robot` (ตัดนามสกุล แล้วขึ้นต้นด้วยตัวใหญ่) เรื่องการตั้งชื่อ suite จะกลับมาอีกครั้งในบท 06
- `--outputdir results` บอกให้เก็บไฟล์ผลลัพธ์ไว้ในโฟลเดอร์ `results/` ถ้าไม่ใส่ ไฟล์จะไปกองอยู่ในโฟลเดอร์ที่สั่งรัน

## ขั้นที่ 3 — เปิดไฟล์ผลลัพธ์

ใน `results/` มี 3 ไฟล์:

| ไฟล์ | ใช้ทำอะไร | เปิดเมื่อไร |
|---|---|---|
| `report.html` | ภาพรวม: ผ่านกี่ test, fail กี่ test, แยกตาม suite และ tag | ส่งให้หัวหน้า หรือดูว่ารอบนี้ผ่านไหม |
| `log.html` | ทุก keyword ที่รัน พร้อม argument, ค่าที่ได้ และข้อความ error | **ทุกครั้งที่มี test fail** |
| `output.xml` | ข้อมูลดิบของการรัน | ให้เครื่องมืออื่นอ่าน เช่น `rebot` รวมผล หรือ CI |

เปิด `results\log.html` ใน browser แล้วกดขยาย test `Text Should Match` จะเห็นข้อความ `สวัสดี Robot Framework` ที่ keyword `Log` เขียนไว้ นี่คือวิธีที่เราจะ "พิมพ์ค่าออกมาดู" ตลอดคอร์ส

## ขั้นที่ 4 — ทำให้ fail แล้วอ่าน error

การอ่าน error ให้เป็นสำคัญกว่าการเขียน test ที่ผ่าน ไฟล์ด้านล่างมี test ที่ **ตั้งใจให้ fail** 2 ตัว สร้างแล้วรันดู

ไฟล์ `tests/robot-step-by-step/step01/mistakes.robot`

```robotframework
*** Test Cases ***
Robot Does Not Calculate
    Should Be Equal As Numbers    1 + 1    2

Text Is Not A Number
    Should Be Equal    2    2.0
```

```powershell
robot --outputdir results mistakes.robot
```

```
Robot Does Not Calculate                                              | FAIL |
ValueError: '1+1' cannot be converted to a floating point number: could not convert string to float: '1+1'
------------------------------------------------------------------------------
Text Is Not A Number                                                  | FAIL |
2 != 2.0
```

ทำไมถึง fail:

- **`1 + 1` ไม่ถูกคำนวณ** ทุก argument ที่เขียนในไฟล์ `.robot` เป็น **ข้อความ** เสมอ keyword `Should Be Equal As Numbers` พยายามแปลงข้อความ `1 + 1` เป็นตัวเลขแล้วแปลงไม่ได้ (การคำนวณจริงทำได้ด้วย keyword `Evaluate` ซึ่งจะใช้ในบท 02)
- **`2` กับ `2.0` ไม่เท่ากัน** เมื่อเทียบเป็นข้อความ เพราะ `Should Be Equal` เทียบตัวอักษร ถ้าต้องการเทียบเป็นตัวเลขให้ใช้ `Should Be Equal As Numbers` เหมือน test `Numbers Should Match` ในขั้นที่ 1

## ขั้นที่ 5 — return code

ทุกครั้งที่ `robot` รันจบ มันจะคืน **ตัวเลข** ให้ระบบ (return code) ซึ่ง CI ใช้ตัดสินว่างานผ่านหรือไม่ ดูได้ทันทีหลังรันด้วย `$LASTEXITCODE` ใน PowerShell

```powershell
robot --outputdir results hello.robot
$LASTEXITCODE        # 0
robot --outputdir results mistakes.robot
$LASTEXITCODE        # 2
```

| return code | ความหมาย (User Guide §3.1.3) |
|---|---|
| 0 | ทุก test ผ่าน |
| 1–249 | **จำนวน test ที่ fail** |
| 250 | fail 250 test ขึ้นไป |
| 251 | สั่งพิมพ์ help หรือ version |
| 252 | ข้อมูลหรือตัวเลือกบน command line ผิด (เช่น `--include` tag ที่ไม่มี test ไหนติด) |
| 253 | ผู้ใช้กดหยุดระหว่างรัน |
| 255 | error ภายในที่ไม่คาดคิด |

## ผิดบ่อย

**เว้นวรรคช่องเดียว** — ช่องว่าง 1 ช่องไม่นับเป็นตัวแบ่งช่อง Robot จึงอ่านชื่อ keyword กับ argument ติดกันเป็นชื่อเดียว

ไฟล์ `tests/robot-step-by-step/step01/broken.robot`

```robotframework
*** Test Cases ***
Only One Space
    Should Be Equal ShopLab    ShopLab
```

```
Only One Space                                                        | FAIL |
No keyword with name 'Should Be Equal ShopLab' found. Did you try using keyword 'BuiltIn.Should Be Equal' and forgot to use enough whitespace between keyword and arguments?
```

ข้อความ error บอกตรง ๆ ว่า "ลืมเว้นช่องว่างให้พอ" กฎใน User Guide §2.1.3 คือ ตัวแบ่งช่องต้องเป็น **ช่องว่าง 2 ช่องขึ้นไป หรือ tab 1 ตัวขึ้นไป** และ §2.1.6 แนะนำให้ใช้ 4 ช่องเพื่อให้อ่านง่าย

**อื่น ๆ ที่เจอบ่อย:**

- พิมพ์หัว section ผิด เช่น `*** Test Case ***` (ขาด s) — ใช้ชื่อเต็ม `*** Test Cases ***`
- ลืมย่อหน้าขั้นตอน — บรรทัดที่ไม่ย่อหน้าจะกลายเป็นชื่อ test ใหม่ที่ไม่มีขั้นตอน
- ใช้ VS Code แล้วตั้งให้กด Tab เป็น tab จริง แต่บางบรรทัดเป็นช่องว่าง — ใช้ช่องว่าง 4 ช่องทั้งไฟล์ (ส่วนเสริม **RobotCode** ช่วยไฮไลต์ให้เห็น)

## ✅ ตรวจตัวเอง

- [ ] `robot --outputdir results hello.robot` ได้ `3 tests, 3 passed, 0 failed` และ `$LASTEXITCODE` เป็น 0
- [ ] เปิด `log.html` แล้วหาข้อความ `สวัสดี Robot Framework` เจอ
- [ ] รัน `mistakes.robot` แล้วอธิบายได้ว่าแต่ละ test fail เพราะอะไร และ `$LASTEXITCODE` เป็น 2 เพราะอะไร

## แบบฝึก

เพิ่ม test ชื่อ `Text Should Start With Welcome` ใน `hello.robot` ที่ตรวจว่าข้อความ `Welcome to ShopLab` ขึ้นต้นด้วย `Welcome` (ใบ้: ค้น keyword ที่ขึ้นต้นด้วย `Should Start` ในเอกสาร BuiltIn) แล้วลองเปลี่ยนให้ fail เพื่อดูข้อความ error ของ keyword นี้

<details><summary>แนวคำตอบ</summary>

```robotframework
Text Should Start With Welcome
    Should Start With    Welcome to ShopLab    Welcome
```

ถ้าเปลี่ยน `Welcome` เป็น `Hello` test จะ fail และข้อความ error จะบอกทั้งข้อความจริงและคำที่คาดว่าจะขึ้นต้น

</details>

## สรุป

- ไฟล์ `.robot` คือตาราง: ช่องแรกเป็น keyword ช่องต่อไปเป็น argument ตัวแบ่งช่องคือช่องว่าง 2 ช่องขึ้นไป (แนะนำ 4)
- argument ทุกตัวเป็นข้อความ จนกว่า keyword จะแปลงเอง
- `log.html` คือที่แรกที่ต้องเปิดเมื่อ fail · return code = จำนวน test ที่ fail

## 📖 อ่านต่อในคู่มือช่าง

- [คู่มือช่าง บท 2 · ติดตั้ง รันครั้งแรก และอ่านผลลัพธ์](../site/handbook/robot-framework-handbook.html#c2) — 3 ไฟล์ผลลัพธ์ และการล็อกเวอร์ชันใน `requirements.txt`
- [คู่มือช่าง บท 3 · ไวยากรณ์: ทุกอย่างคือตารางที่คั่นด้วยช่องว่าง](../site/handbook/robot-framework-handbook.html#c3) — กฎช่องว่างแบบละเอียดกว่าบทนี้ และการ escape ที่ใช้บ่อย เช่น `${EMPTY}`

> ตัวอย่างในคู่มือช่างใช้ SeleniumLibrary และระบบสมมติ CoreApp ส่วนคอร์สนี้ใช้ Browser library กับ ShopLab หลักการเหมือนกัน แต่ชื่อ keyword ต่างกัน (เช่น `Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) Field Manual หัวข้อ 8 อธิบายว่าทั้งสองเป็นชั้นคุม browser ของ Robot คนละตัว (Selenium กับ Playwright)

[← สารบัญ](README.md) · [บท 02 →](02-variables-and-keywords.md)

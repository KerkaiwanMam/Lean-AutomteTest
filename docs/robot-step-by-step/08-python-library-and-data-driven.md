# 08 · Python library และ data-driven test

> ⏱ 90 นาที · เขียน keyword ด้วย Python สำหรับงานแปลงข้อมูลที่ไม่ต้องแตะ browser เก็บไว้ใน `libraries/` แล้วทำ test แบบ data-driven ที่ใช้ keyword เดียวกับข้อมูลหลายแถว · เฉลย: `tests/robot-step-by-step/step08/`

## เป้าหมาย

1. เขียนไฟล์ Python ที่มี keyword ด้วย `@keyword` และ import ด้วย `Library    path/to/file.py`
2. ใช้ `FOR` วนอ่านค่าจากหลาย element แล้วส่งให้ keyword Python
3. ใช้ `Test Template` ทำ data-driven test และบอกได้ว่าเมื่อไรควรใช้
4. พิสูจน์ว่า test จับบั๊กได้จริงด้วย Bug Mode ของ ShopLab

## ทำไมต้องรู้เรื่องนี้

งานบางอย่างเขียนใน Robot ได้แต่อ่านยาก เช่น "ตัดสัญลักษณ์ ฿ และ , ออกจาก `฿1,016.50` แล้วแปลงเป็นตัวเลข" หรือ "ตรวจว่าตัวเลขทั้งรายการเรียงจากน้อยไปมาก แล้วบอกว่าตัวไหนผิด" ใน Python เขียนได้ไม่กี่บรรทัด และ **ทดสอบได้โดยไม่ต้องเปิด browser**

ส่วน data-driven แก้ปัญหาอีกแบบ: test 3 ตัวที่ต่างกันแค่ข้อมูล (หมวด books 6 ชิ้น, electronics 7 ชิ้น, home 5 ชิ้น) ไม่ควรต้องเขียนขั้นตอนซ้ำ 3 รอบ

## ขั้นที่ 1 — keyword ภาษา Python

สร้างโฟลเดอร์ `libraries/` ที่ root ของ workspace (ข้าง `resources/` และ `tests/`)

ไฟล์ `tests/robot-step-by-step/step08/libraries/price_tools.py`

```python
"""Keyword ที่เขียนด้วย Python: งานคำนวณ/แปลงข้อมูลที่ไม่ต้องแตะ browser จึงทดสอบแยกได้ง่าย"""
import re

from robot.api.deco import keyword


@keyword("Parse Price")
def parse_price(text):
    """แปลงข้อความราคา เช่น ``฿1,016.50`` เป็นตัวเลข ``1016.5``"""
    cleaned = re.sub(r"[^\d.]", "", text)
    if not cleaned:
        raise ValueError(f"อ่านราคาจาก '{text}' ไม่ได้")
    return float(cleaned)


@keyword("Prices Should Be In Ascending Order")
def prices_should_be_in_ascending_order(prices):
    """fail พร้อมบอกตำแหน่งแรกที่เรียงผิด"""
    for i in range(1, len(prices)):
        if prices[i] < prices[i - 1]:
            raise AssertionError(f"ราคาลำดับที่ {i + 1} ({prices[i]}) น้อยกว่าลำดับที่ {i} ({prices[i - 1]})")
```

กติกาที่ต้องรู้:

- `@keyword("Parse Price")` ตั้งชื่อ keyword ที่ Robot เห็น (ถ้าไม่ใส่ Robot แปลงชื่อฟังก์ชัน `parse_price` เป็น `Parse Price` ให้เองก็ได้ แต่ใส่ไว้ให้ค้นหาง่าย)
- **คืนค่า** ด้วย `return` → ใน Robot รับด้วย `${price}=    Parse Price    ...`
- **ทำให้ test fail** ด้วยการ `raise` exception ข้อความใน exception คือข้อความ error ที่เห็นใน console และ `log.html` จึงควรบอกให้ชัดว่าผิดตรงไหน
- ไฟล์นี้ **ไม่ import Browser** ถ้าวันหนึ่งต้อง import แปลว่ากำลังเอางาน browser มาใส่ผิดที่ (M12 §1 ตาราง "ห้ามมี")

## ขั้นที่ 2 — import และใช้ใน page resource

เพิ่ม 3 อย่างใน `resources/pages/catalog_page.resource`: import library 2 ตัว, locator 2 ตัว (`SORT_SELECT`, `PRODUCT_PRICE`) และ keyword 2 ตัวท้ายไฟล์

ไฟล์ `tests/robot-step-by-step/step08/resources/pages/catalog_page.resource`

```robotframework
*** Settings ***
Documentation       หน้ารายการสินค้า (/)
Resource            ../common.resource
Library             Collections
Library             ../../libraries/price_tools.py


*** Variables ***
${SEARCH_INPUT}         data-testid=search-input
${SEARCH_BUTTON}        data-testid=search-button
${CATEGORY_SELECT}      data-testid=category-select
${SORT_SELECT}          data-testid=sort-select
${PRODUCT_CARD}         data-testid=product-card
${PRODUCT_PRICE}        data-testid=product-price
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

Sort Products By
    [Arguments]    ${value}
    Select Options By    ${SORT_SELECT}    value    ${value}
    Wait For Product List

Get Product Prices
    ${elements}=    Get Elements    ${PRODUCT_PRICE}
    VAR    @{prices}
    FOR    ${element}    IN    @{elements}
        ${text}=    Get Text    ${element}
        ${price}=    Parse Price    ${text}
        Append To List    ${prices}    ${price}
    END
    RETURN    ${prices}
```

อ่าน `Get Product Prices` ทีละบรรทัด:

1. `Get Elements` คืน **list** ของ element ราคาทุกตัวบนหน้า
2. `VAR    @{prices}` สร้าง list ว่าง
3. `FOR ... IN    @{elements}` วนทีละ element (ตรงนี้ใช้ `@{}` เพื่อกระจาย list เป็นค่าทีละตัวให้ลูป ตามที่บอกไว้ในบท 02) และปิดลูปด้วย `END`
4. ในลูป: อ่านข้อความ → ส่งให้ `Parse Price` (Python) → ต่อท้าย list ด้วย `Append To List` ของ library **Collections** (library มาตรฐานที่มากับ Robot แต่ต้อง import)

**path ของ library นับจากไฟล์ที่ import** เหมือน `Resource` ไฟล์นี้อยู่ `resources/pages/` จึงต้องขึ้น 2 ชั้น `../../libraries/price_tools.py` และต้องมีนามสกุล `.py` (User Guide §2.5.2)

## ขั้นที่ 3 — test ที่ใช้ keyword Python

ใน `tests/02__catalog.robot` เปลี่ยน test หมวด books (จะย้ายไปเป็น data-driven ในขั้นที่ 4) เป็น test เรียงราคา:

ไฟล์ `tests/robot-step-by-step/step08/tests/02__catalog.robot`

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

Prices Go Up When Sorted By Price
    Sort Products By    price_asc
    ${prices}=    Get Product Prices
    Prices Should Be In Ascending Order    ${prices}


*** Keywords ***
Open Catalog
    Open Page    /
    Wait For Product List
```

test ใหม่ยังอ่านเป็นภาษาธุรกิจ 3 บรรทัด คนอ่านไม่ต้องรู้ว่าข้างหลังมีทั้ง Browser, Collections และ Python

## ขั้นที่ 4 — data-driven ด้วย Test Template

เมื่อ test หลายตัวทำขั้นตอนเดียวกันต่างกันแค่ข้อมูล ให้ทำ keyword 1 ตัวแล้วประกาศเป็น **template** ทุกแถวใน `*** Test Cases ***` จะกลายเป็น argument ของ keyword นั้น (User Guide §2.2.8)

ไฟล์ `tests/robot-step-by-step/step08/tests/03__categories.robot`

```robotframework
*** Settings ***
Documentation       Data-driven: keyword เดียว ข้อมูลหลายแถว แต่ละแถวเป็น 1 test
Resource            ../resources/pages/catalog_page.resource
Test Setup          Open Catalog
Test Template       Category Should Show Products
Test Tags           catalog    data-driven


*** Test Cases ***                CATEGORY       COUNT
Books Category                    books          6
Electronics Category              electronics    7
Home Category                     home           5


*** Keywords ***
Open Catalog
    Open Page    /
    Wait For Product List

Category Should Show Products
    [Arguments]    ${category}    ${count}
    Filter By Category    ${category}
    Product Count Should Be    ${count}
```

- `Test Template    Category Should Show Products` บอกว่าทุก test ในไฟล์นี้คือการเรียก keyword นี้
- แถว `Books Category    books    6` = test ชื่อ `Books Category` ที่เรียก `Category Should Show Products    books    6`
- `CATEGORY` และ `COUNT` ในบรรทัดหัว section เป็นแค่หัวคอลัมน์ให้คนอ่าน Robot ไม่ใช้
- จำนวนสินค้าต่อหมวดมาจากข้อมูล seed (`GET /api/categories` ของ ShopLab ตอบ books 6, electronics 7, home 5)
- `Open Catalog` ซ้ำกับใน `02__catalog.robot` แล้ว ถึงเวลาย้ายไป `catalog_page.resource` (เป็นแบบฝึกท้ายบท)

**เมื่อไรควรใช้ template:** ขั้นตอนเหมือนกันทุกตัว ต่างแค่ข้อมูล และข้อมูลมีหลายแถว ถ้าแต่ละ test มีขั้นตอนต่างกัน ให้เขียน test ธรรมดา ถ้าข้อมูลมีเป็นร้อยแถวหรืออยู่ในไฟล์ CSV/Excel ให้ใช้ DataDriver (M12 §3, Lab 12.2)

## ขั้นที่ 5 — รันทั้งโปรเจกต์

```powershell
robot --outputdir results tests
```

```
Tests.Login                                                           | PASS |
3 tests, 3 passed, 0 failed
Tests.Catalog                                                         | PASS |
3 tests, 3 passed, 0 failed
Tests.Categories :: Data-driven: keyword เดียว ข้อมูลหลายแถว แต่ละ... | PASS |
3 tests, 3 passed, 0 failed
Tests :: ตั้งค่าของทั้งโฟลเดอร์ tests                                 | PASS |
9 tests, 9 passed, 0 failed
```

## ขั้นที่ 6 — พิสูจน์ว่า test จับบั๊กได้

test ที่เขียวทุกครั้งยังไม่ได้พิสูจน์อะไร ShopLab มี **Bug Mode** ที่ฝังบั๊กไว้ (ภาพรวมหลักสูตร §9) เปิดแล้วรันดู:

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/config -ContentType application/json -Body '{"bugMode": true}'
robot --outputdir results tests
Invoke-RestMethod -Method Post -Uri http://localhost:3000/api/test/reset
```

ตอนเขียนบทนี้ มี test fail 4 ตัว (`$LASTEXITCODE` = 4) หนึ่งในนั้นคือ test เรียงราคา:

```
Prices Go Up When Sorted By Price                                     | FAIL |
ราคาลำดับที่ 7 (1350.0) น้อยกว่าลำดับที่ 6 (12900.0)
```

ข้อความนี้มาจาก `raise AssertionError` ใน `price_tools.py` บอกตำแหน่งและค่าที่เรียงผิดได้ทันที ลองเดาว่าบั๊กเรียงราคาแบบไหนถึงวาง 12,900 ไว้ก่อน 1,350 (ใบ้: ถ้าเรียงเป็นข้อความ ไม่ใช่ตัวเลข) แล้วดู test fail อีก 3 ตัวใน `log.html` ว่าจับอะไรได้

**อย่าลืม reset** ShopLab หลังทดลอง (บรรทัดที่ 3) ไม่อย่างนั้นบทอื่นจะ fail ตาม

## ผิดบ่อย

- **ลืม `.py` หรือนับ `../` ผิดใน `Library`** — Robot แจ้ง `[ ERROR ]` ว่า import library ไม่ได้ แล้ว test ที่ใช้ keyword นั้น fail ด้วย `No keyword with name ... found.` เหมือนกรณี resource ในบท 05
- **แก้ไฟล์ `.py` แล้วผลไม่เปลี่ยน** — ตรวจว่าแก้ไฟล์ที่ถูก import จริง (ดู path ใน `log.html` ส่วน Settings) ไม่ใช่ไฟล์ชื่อเดียวกันที่อื่น
- **คืน list จาก Python แล้วใช้ `@{}` รับ** — รับค่าคืนด้วย `${prices}=` ทั้งก้อนง่ายกว่า แล้วใช้ `@{prices}` เฉพาะตอนต้องกระจายในลูป
- **ใส่ test ปกติปนในไฟล์ที่มี `Test Template`** — ทุก test ในไฟล์จะถูกตีความเป็นข้อมูลของ template ใช้ไฟล์แยก หรือปิดเฉพาะ test นั้นด้วย `[Template]    NONE`

## ✅ ตรวจตัวเอง

- [ ] `robot --outputdir results tests` ได้ `9 tests, 9 passed, 0 failed`
- [ ] เปิด Bug Mode แล้ว test เรียงราคา fail พร้อมข้อความที่บอกตำแหน่ง · reset แล้วกลับมาผ่าน
- [ ] `price_tools.py` ไม่มีคำว่า `Browser`

## แบบฝึก

1. ย้าย `Open Catalog` ที่ซ้ำกันใน `02__catalog.robot` และ `03__categories.robot` ไปไว้ใน `catalog_page.resource` แล้วรันให้ผ่านเหมือนเดิม
2. เพิ่มแถว `Fashion Category` และ `Sports Category` ในไฟล์ data-driven (ดูจำนวนจริงจาก `http://localhost:3000/api/categories`)
3. (Python) เขียน keyword `Prices Should Be In Descending Order` แล้วเพิ่ม test เรียงราคาจากมากไปน้อย (ค่าใน dropdown คือ `price_desc` ตรวจจาก DevTools ก่อนใช้)

<details><summary>แนวคำตอบ</summary>

1. ตัด `Open Catalog` ออกจาก `*** Keywords ***` ของทั้งสองไฟล์ แล้ววางท้าย `catalog_page.resource` (ไฟล์ test เรียกได้เพราะ import ไฟล์นี้อยู่แล้ว)
2. API ตอบ fashion 5 และ sports 5 ตอนเขียนบทนี้:

```robotframework
Fashion Category                  fashion        5
Sports Category                   sports         5
```

3. คัดลอกฟังก์ชันเดิมแล้วกลับเครื่องหมายเปรียบเทียบเป็น `prices[i] > prices[i - 1]` และเปลี่ยนข้อความ error ให้ตรง ตรวจค่า `value` ของตัวเลือกใน dropdown จริงก่อนเขียน test

</details>

## สรุป

- งานแปลงหรือคำนวณข้อมูล → keyword Python ใน `libraries/` · คืนค่าด้วย `return` · fail ด้วย `raise` พร้อมข้อความที่บอกต้นเหตุ
- path ของ `Library` นับจากไฟล์ที่ import และต้องมี `.py`
- ขั้นตอนเหมือนกัน ข้อมูลต่างกัน → `Test Template` · ข้อมูลอยู่ในไฟล์ → DataDriver (M12)
- test ที่ดีต้องพิสูจน์ได้ว่าจับบั๊กได้ ไม่ใช่แค่เขียว

## 📖 อ่านต่อในคู่มือช่าง

- [คู่มือช่าง บท 10 · Data-Driven: แยกข้อมูลออกจากขั้นตอน](../site/handbook/robot-framework-handbook.html#c10) — `Test Template` กับ `[Template]` และการเก็บข้อมูลเคสในไฟล์ CSV ให้ tester เพิ่มเคสได้โดยไม่แตะโค้ด
- [คู่มือช่าง บท 19 · เขียน Python library และ listener ของตัวเอง](../site/handbook/robot-framework-handbook.html#c19) — `@keyword` แบบละเอียด และ listener สำหรับเก็บข้อมูลระหว่างรัน
- [คู่มือช่าง บท 6 · Control Flow: IF, FOR, WHILE, TRY](../site/handbook/robot-framework-handbook.html#c6) — `FOR` แบบอื่น ๆ และ `IF`/`WHILE`/`TRY` ที่บทนี้ไม่ได้ใช้

> ตัวอย่างในคู่มือช่างใช้ SeleniumLibrary และระบบสมมติ CoreApp ส่วนคอร์สนี้ใช้ Browser library กับ ShopLab หลักการเหมือนกัน แต่ชื่อ keyword ต่างกัน (เช่น `Input Text` ↔ `Fill Text`, `Click Element` ↔ `Click`) Field Manual หัวข้อ 8 อธิบายว่าทั้งสองเป็นชั้นคุม browser ของ Robot คนละตัว (Selenium กับ Playwright)

[← บท 07](07-config-and-environments.md) · [บท 09 →](09-project-structure-guide.md)

# M07 — Web Fundamentals for Testers: DOM, Locators, HTTP, DevTools

> **Level 2 · Automation Foundations** · ⏱ 8 ชม. · Prerequisite: M06
> สาเหตุอันดับ 1 ของ test เปราะ = **locator ไม่ดี** · อันดับ 2 = **ไม่เข้าใจการโหลดแบบ async**

## 🎯 Learning Objectives
1. อ่านโครงสร้าง **HTML/DOM** และ **accessibility tree** ได้
2. เขียน **CSS selector** และ **XPath** ได้ และรู้ว่าเมื่อไหร่ "ไม่ควร" ใช้
3. ใช้ **locator strategy** ตามลำดับความทนทาน (role → label → text → test id → CSS → XPath)
4. อธิบาย **HTTP** (method, status, header, body), **cookie/session/token**, **CORS**
5. ใช้ **Chrome DevTools** (Elements, Console, Network, Application) เพื่อ debug และเก็บหลักฐาน

---

## 📖 1. HTML, DOM และ Accessibility Tree

```html
<form id="login-form" data-testid="login-form">
  <label for="username">Username</label>
  <input id="username" name="username" type="text" data-testid="username">
  <button type="submit" data-testid="login-button"><span>Login</span></button>
</form>
```
- **DOM** = ต้นไม้ของ element ที่ browser สร้าง (JavaScript เปลี่ยนได้ตลอดเวลา — ต่างจาก "View source")
- **Accessibility tree** = สิ่งที่ screen reader เห็น: *role* (`button`, `textbox`, `link`, `heading`) + *accessible name* ("Login")
  → Playwright `getByRole('button', { name: 'Login' })` ค้นจาก tree นี้ = ทดสอบแบบเดียวกับที่ผู้ใช้ "รับรู้" หน้าเว็บ

## 📖 2. Locator Strategy — เลือกอะไรก่อน

| ลำดับ | ประเภท | Playwright | Robot (Browser) | ทนทาน | หมายเหตุ |
|---|---|---|---|---|---|
| 1 | Role + name | `getByRole('button', {name:'Login'})` | `role=button[name="Login"]` | ⭐⭐⭐⭐ | ทดสอบ a11y ไปในตัว |
| 2 | Label | `getByLabel('Username')` | `id=username` / label | ⭐⭐⭐⭐ | form fields |
| 3 | Placeholder / Text | `getByPlaceholder()`, `getByText()` | `text=...`, `"..."` | ⭐⭐⭐ | ระวังข้อความเปลี่ยน/แปลภาษา |
| 4 | Test ID | `getByTestId('login-button')` | `data-testid=login-button` | ⭐⭐⭐⭐⭐ | ต้องตกลงกับ dev — เสถียรที่สุด |
| 5 | CSS | `locator('#username')`, `locator('.btn.primary')` | `css=...` | ⭐⭐ | class เปลี่ยนตาม design |
| 6 | XPath | `locator('//button[text()="Login"]')` | `xpath=...` | ⭐ | ยาว เปราะ ใช้เป็นทางเลือกสุดท้าย |

**ห้ามใช้:** id ที่สุ่ม (`#btn-x8k2f1`), index ลอยๆ (`div:nth-child(7)`), XPath แบบ absolute (`/html/body/div[2]/div/form/button`), class ที่สร้างโดย CSS-in-JS (`.css-1q2w3e`)
ฝึกได้ที่ ShopLab `/lab` การ์ด **3. Dynamic IDs & classes**

> ⚠️ **ระวัง accessible name ที่เปลี่ยนตาม state:** ปุ่ม Login เปลี่ยนเป็น "Signing in…" ระหว่างโหลด → `getByRole('button', {name:'Login'})` หาไม่เจอระหว่างนั้น — reference framework จึงใช้ `getByTestId('login-button')` (ดู `src/pages/LoginPage.ts`)

### CSS selector cheat sheet
```css
#id                     .class                   tag
[data-testid="cart-row"]                        [name^="field_"]   /* ขึ้นต้นด้วย */
[data-testid="cart-row"][data-sku="ELEC-001"]   /* หลาย attribute */
form#login-form > button                        /* ลูกโดยตรง */
.product-card .price                            /* ลูกหลาน */
tr:nth-child(2) td:nth-child(4)                 /* ตำแหน่ง — ใช้กับตารางที่ลำดับมีความหมาย */
```

### XPath ที่ควรรู้ (สำหรับกรณีจำเป็น)
```xpath
//button[normalize-space()="Save changes"]
//tr[td[2]="ELEC-001"]/td[4]                  ← หา cell ในแถวที่มีค่า X (ตาราง)
//label[contains(.,"Username")]/following-sibling::input
//*[@data-testid="product-card"][.//text()[contains(.,"Mouse")]]
```

### อ่าน XPath ให้ออก: 3 ส่วน และ 4 กับดัก
XPath หนึ่งประโยคคือ **ขั้น (step) ต่อกัน** แต่ละขั้นมี 3 ส่วน (REF-135 §2.1–2.5):

| ส่วน | ตอบคำถาม | ตัวอย่าง |
|---|---|---|
| axis — ทิศทาง | เดินไปทางไหน | `//` = ลูกหลานทุกชั้น · `/` = ลูกชั้นเดียว · `..` = พ่อ · `ancestor::` · `following-sibling::` |
| node test — ชนิด | หาอะไร | `div`, `input`, `*`, `text()` |
| predicate — เงื่อนไข | ตัวไหนที่ใช่ | `[@role='tab']`, `[normalize-space(.)='Amount']` |

**เล็งพ่อก่อน แล้วค่อยลงลูก:** ฟอร์มมี `<input>` หน้าตาเหมือนกันเป็นสิบช่อง สิ่งที่แยกมันออกจากกันคือ label ที่อยู่ **ข้าง** ช่อง ไม่ได้อยู่ **ใน** ช่อง จึงต้องเลือก "กล่องที่มี label นั้น" ก่อน แล้วค่อยหยิบช่องกรอกในกล่อง — ถ้าอ่านออกเสียงเป็นประโยคไม่ได้ แปลว่ายังไม่ดีพอ
```xpath
//div[contains(concat(' ', normalize-space(@class), ' '), ' ll-item ')][span[normalize-space(.)='Amount']]//input
```
*"ช่องกรอกในกล่องฟอร์ม ที่ label เขียนว่า Amount พอดี"* — ทดลองได้ที่ `/lab` การ์ด 16

| กับดัก | ผลที่วัดได้บน `/lab` การ์ด 16 | ทางแก้ |
|---|---|---|
| `text()` ไม่ใช่ `.` — `text()` คือ text node ลูกตรงเท่านั้น (REF-135 §2.3) ส่วน `.` ในฟังก์ชันคือข้อความทั้งหมดข้างใน | แท็บ `<div><span>Loan</span> details</div>`: `normalize-space(text())='Loan details'` เจอ **0** · `normalize-space(.)='Loan details'` เจอ **1** | ใช้ `.` เมื่อข้อความอาจถูกห่อด้วย tag ข้างใน |
| `.//` ใน predicate ของ element ที่ซ้อนกัน — `.//` คือลูกหลานทุกชั้นของตัวมันเอง (REF-135 §2.5) | `//li[...][.//span='Customer search']` เจอ **2** (เมนูลูก และเมนูแม่ที่มีเมนูลูกอยู่ข้างใน) — คลิกตัวแรกคือคลิกเมนูแม่ | เล็งที่ตัว title เอง หรือใช้ `./div` ให้เป็นลูกชั้นเดียว |
| `contains()` / `starts-with()` ชนชื่อที่ขึ้นต้นเหมือนกัน | `contains(.,'100-200-1')` เจอ 3 แถว (`-1`, `-10`, `-11`) · `contains(@class,'ll-item')` จับกล่องแม่ `ll-items` ไปด้วย · `starts-with(...,'Amount')` จับ `Amount due` และข้อความ Note | เทียบตรงตัวด้วย `normalize-space(.)='...'` · class ใช้ `concat(' ', normalize-space(@class), ' ')` · การเทียบข้อความแยกตัวพิมพ์เล็ก-ใหญ่ (REF-135 §3.4) |
| อิง attribute ที่ระบบสร้างเอง | `id` และ `data-v-xxxxxx` เปลี่ยนทุกครั้งที่กด Re-render — locator ที่ก๊อปจาก DevTools เจอ **0** | ข้อความที่ผู้ใช้เห็น · `role` · `data-testid` ที่ขอทีม dev ใส่ให้ |

**เทคนิคที่ใช้บ่อย:** หาแถวจากค่าในคอลัมน์แรก แล้วหาคอลัมน์จาก **ชื่อหัวคอลัมน์** แทนเลขตำแหน่ง — `//tr[td[1][normalize-space(.)='100-200-10']]/td[count(//th[normalize-space(.)='Status']/preceding-sibling::th)+1]` (ถ้าใช้ `contains(.,'Status')` จะนับ `Status changed` ด้วย แล้วได้คอลัมน์ถัดไป)

**ห้ามใช้ "Copy XPath" ของ DevTools ลงโค้ด** — ได้ path แบบ `/html/body/div[2]/...` ที่พังทันทีเมื่อมี element เพิ่มตรงกลาง ใช้ได้แค่ตอนสำรวจว่า element อยู่ตรงไหน · ทดสอบ XPath ด้วย `$x("...")` ใน Console ซึ่งคืน array ของ element ที่ตรง (REF-136) — **เป้าหมายคือ 1 ตัว** และนับซ้ำในสภาพหน้าจอที่ต่างกัน (เปิด dialog, เปิดแท็บอื่น) เพราะ XPath ที่เจอ 1 ตัวตอนหน้าเปล่าอาจเจอ 2 ตัวตอนเปิด dialog

**เมื่อไหร่ใช้ CSS แทน:** หาจาก id/class/attribute ล้วน ๆ → CSS สั้นกว่า · ต้องกรองด้วย **ข้อความ** หรือ **เดินขึ้นไปหาพ่อ** → XPath (Playwright ใช้ `filter({ hasText })` แทนได้ ดูหัวข้อถัดไป)

### Chaining & filtering (แนวทางสมัยใหม่แทน XPath ยาวๆ)
```ts
page.getByTestId('cart-row').filter({ hasText: 'Wireless Mouse' }).getByRole('button', { name: /Remove/ })
page.locator('[data-testid="product-card"][data-sku="ELEC-001"]').getByRole('button', { name: 'Add to cart' })
```

## 📖 3. Shadow DOM, iframe และ window
- **Shadow DOM** — component ห่อ DOM ไว้ข้างใน: *open* root → Playwright/Browser lib เจาะเข้าได้อัตโนมัติ (**ยกเว้น XPath** ซึ่งไม่เจาะ shadow root), *closed* root → เข้าไม่ได้ ต้องคุยกับ dev
- **iframe** — เอกสารแยก ต้องสลับ context (`frameLocator`, Browser lib `>>>`)
- **New tab/popup** — เป็น page ใหม่ ต้องรอ event (`context.waitForEvent('page')`)
ฝึกทั้งหมดที่ `/lab` การ์ด 4, 5, 7

## 📖 4. HTTP พื้นฐาน

```
POST /api/auth/login HTTP/1.1               ← method + path
Host: localhost:3000
Content-Type: application/json              ← headers
{"username":"customer","password":"…"}      ← body

HTTP/1.1 200 OK                              ← status
Set-Cookie: sl_token=eyJ…; HttpOnly; SameSite=Lax
Content-Type: application/json; charset=utf-8
{"token":"eyJ…","user":{…}}
```

| Method | ใช้ทำ | Idempotent? |
|---|---|---|
| GET | อ่าน | ✅ |
| POST | สร้าง / action | ❌ |
| PUT | แทนที่ทั้งก้อน | ✅ |
| PATCH | แก้บางส่วน | ⚠️ ขึ้นกับการออกแบบ |
| DELETE | ลบ | ✅ |

| Status | ความหมาย | ShopLab ตัวอย่าง |
|---|---|---|
| 200/201/204 | สำเร็จ / สร้างแล้ว / ไม่มี body | login, add to cart, logout |
| 400 | input ผิด | `VALIDATION_ERROR`, `INVALID_JSON` |
| 401 | ยังไม่ยืนยันตัวตน | เรียก `/api/cart` โดยไม่ login |
| 402 | ชำระเงินไม่สำเร็จ | บัตร 4000…0002 |
| 403 | ไม่มีสิทธิ์ | customer เรียก `/api/admin/*` |
| 404 | ไม่พบ | product 99999 / order ของคนอื่น |
| 409 | ขัดแย้งกับสถานะ | stock ไม่พอ, เปลี่ยนสถานะ order ผิด |
| 423 | ถูกล็อก | บัญชี locked |
| 5xx | server ผิดพลาด | chaos `failureRate` → 503 |

### Cookie vs Token
- ShopLab login คืน **token** ใน body *และ* ตั้ง **cookie `sl_token` (HttpOnly)** — browser ส่ง cookie อัตโนมัติ, API client ส่ง `Authorization: Bearer <token>`
- เคล็ดลับ automation: **login ผ่าน API แล้วฉีด cookie** เข้า browser = เร็วและเสถียรกว่า login ผ่าน UI ทุก test (ดู fixture `userPage`)
- บทเรียนจาก Postman: cookie jar ส่ง cookie อัตโนมัติ ทำให้ test "ไม่มี token → 401" ได้ 200 — ต้องปิด cookie ใน request นั้น

## 📖 5. Chrome DevTools สำหรับ tester
- **Elements** — ดู DOM จริง, ทดสอบ selector: `Ctrl+F` ใน Elements แล้วพิมพ์ CSS/XPath, ดู Accessibility pane
- **Console** — `$$('[data-testid="product-card"]').length`, `$x('//button')`, ดู JS error
- **Network** — ดู request/response, status, timing, **Copy as cURL**, export **HAR** แนบ bug, throttling (Slow 3G)
- **Application** — cookie, localStorage (`sl_lang`), sessionStorage (`sl_coupon`)
- **Recorder / Lighthouse** — บันทึก flow, ตรวจ performance/a11y เบื้องต้น

---

## 🧪 Lab 07.1 — Locator challenge (60 นาที)
ที่หน้า `/lab` เขียน locator (Playwright syntax หรือ CSS) สำหรับ 15 element โดย **ห้ามใช้ id ที่สุ่ม** — เช่น ปุ่ม "Save changes" ในการ์ด 3, ช่องชื่อใน open shadow DOM, แถวที่ 3 ของตาราง employees, ลิงก์ Settings ในเมนู hover, ปุ่ม Greet ใน closed shadow (อธิบายว่าทำไมทำไม่ได้)
ทดสอบด้วย `npx playwright codegen http://localhost:3000/lab` (ปุ่ม "Pick locator") หรือ DevTools

## 🧪 Lab 07.2 — DevTools investigation (45 นาที)
1. เปิด Network แล้ว login → บันทึก request/response ของ `/api/auth/login`, หา cookie ที่ถูกตั้ง
2. ใส่คูปอง SAVE10 ในตะกร้า → หา request ที่คำนวณราคา และ "Copy as cURL" มารันใน terminal
3. เปิด chaos `{"latencyMs": 2000}` → สังเกต spinner และ timing ใน Network
4. เปิด chaos `{"failureRate": 1}` → หน้า catalog แสดงอะไร? status code อะไร? (ปิด chaos หลังจบ)

## 🧪 Lab 07.3 — HTTP ด้วยมือ (30 นาที)
ใช้ curl/Postman ทำให้ได้ status ครบ: 200, 201, 204, 400, 401, 403, 404, 409, 423 — จดคำสั่งที่ใช้

## 🧪 Lab 07.4 — นับให้ได้ 1 ตัว (30 นาที)
ที่ `/lab` การ์ด 16 "Locator lab" เขียน XPath ของ (1) ช่อง Amount (2) แท็บ "Loan details" (3) เมนู "Customer search" (4) ปุ่ม Details ของบัญชี `100-200-1` (5) ค่า Status ของบัญชี `100-200-10` จากชื่อหัวคอลัมน์ — ทดสอบด้วย `$x()` ให้ได้ **1 ตัว** แล้วกด "Re-render" และ "Open quick-search dialog" แล้วนับซ้ำ จดว่าตัวไหนเปลี่ยนและเพราะอะไร (ฝั่ง Robot ทำต่อใน Workbook 3.7)

---

## ✅ Check Your Understanding
1. เรียงลำดับความทนทาน: XPath absolute, `getByRole`, `getByTestId`, `.btn.primary`
2. ทำไม `getByRole` ช่วยตรวจ accessibility ไปในตัว?
3. 401 กับ 403 ต่างกันอย่างไร?
4. ปุ่มใน closed shadow root automate ได้อย่างไร?
5. ทำไมควร login ผ่าน API แทน UI ในเกือบทุก test?

<details><summary>เฉลย</summary>

1. `getByTestId` ≈ `getByRole` > `.btn.primary` > XPath absolute
2. ถ้า element ไม่มี role/accessible name ที่ถูกต้อง (เช่น `<div onclick>` หรือปุ่มไม่มีข้อความ) test จะหาไม่เจอ → บังคับให้ UI เข้าถึงได้
3. 401 = ยังไม่ได้ยืนยันตัวตน/token ไม่ valid · 403 = รู้ว่าเป็นใครแต่ไม่มีสิทธิ์
4. ด้วย locator ปกติไม่ได้ — ขอ dev เปลี่ยนเป็น open/เพิ่ม test hook, หรือทดสอบผ่าน API/component test; ทางเลี่ยงคือคลิกด้วย coordinate/keyboard (เปราะ)
5. เร็วกว่า, ไม่ขึ้นกับ UI login ที่อาจพัง, test โฟกัสสิ่งที่ต้องการทดสอบ — เก็บ UI login ไว้ใน test ของ login เท่านั้น
</details>

## 📋 Skills Checklist
- [ ] เขียน locator ที่ทนทานได้ทุกประเภทใน Elements Lab
- [ ] อ่าน XPath เป็นประโยคได้ และพิสูจน์ด้วย `$x()` ว่าเจอ 1 ตัวในทุกสภาพหน้าจอ
- [ ] อธิบาย HTTP method/status/header และ cookie vs token
- [ ] ใช้ DevTools Network เก็บหลักฐาน (HAR, cURL) ได้

## 🚀 Real-world Notes
- เสนอ **Testability guideline** ให้ทีม dev: ใส่ `data-testid` ใน element ที่มี interaction, ห้ามลบ/เปลี่ยนชื่อโดยไม่แจ้ง, ใช้ semantic HTML (`<button>` ไม่ใช่ `<div>`)
- ใน React/Vue/Angular เพิ่ม `data-testid` ได้ง่าย และสามารถตัดออกตอน build production ได้ถ้าต้องการ

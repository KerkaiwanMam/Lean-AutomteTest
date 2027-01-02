# M17 — Reliability: Flaky Tests, Waits & Debugging

> **Level 4 · Engineering** · ⏱ 5 ชม. · Prerequisite: M10/M12, M16

## 🎯 Learning Objectives
1. นิยามและ **วัด flaky rate** ของ suite
2. วินิจฉัย **root cause** ของ flaky test ตามหมวด (timing, data, environment, test design, product)
3. ใช้ **wait strategy** ที่ถูกต้อง และเลิกใช้ fixed sleep
4. ใช้เครื่องมือ debug: trace viewer, video, HAR, logs, `--repeat-each`, Robot log
5. ออกแบบ **quarantine process** และนโยบาย retry ที่ไม่ซ่อนปัญหา
6. เก็บ **console log และ network error** เป็นหลักฐานอัตโนมัติ และตัดสินได้ว่าอะไรควรทำให้ test แดง

---

## 📖 1. Flaky test คืออะไร และทำไมอันตราย
Test ที่ผลไม่คงที่โดยที่โค้ด/ข้อมูลไม่เปลี่ยน → ทีม **เลิกเชื่อ** ผล automation → "rerun จนเขียว" → บั๊กจริงหลุด
**Flaky rate** = test ที่ทั้ง pass และ fail ใน N รอบ / ทั้งหมด → เป้าหมาย < 1% (นิยามและเป้าหมายของหลักสูตร)

**Playwright จำแนกผลเมื่อเปิด retry เป็น 3 แบบ** (REF-102): **passed** = ผ่านตั้งแต่รอบแรก · **flaky** = รอบแรกล้ม แต่ผ่านเมื่อ retry · **failed** = ล้มทุกรอบ

ใช้คำนวณ **First-run Pass Rate** = passed ÷ จำนวน test ที่รัน (สูตรของหลักสูตร) — test ที่ผ่านเพราะ retry จึงไม่ถูกนับว่าผ่านรอบแรก

## 📖 2. หมวดของสาเหตุ
| หมวด | ตัวอย่าง | ShopLab ฝึกได้ที่ |
|---|---|---|
| **Timing / async** | อ่านค่าก่อน API ตอบ, animation, debounce | chaos `latencyMs`, `/lab` dynamic loading |
| **Test data** | ใช้ข้อมูลร่วมกัน, สมมติลำดับ | ใช้ `customer` ร่วมกันใน parallel |
| **Test order dependency** | test B พึ่ง state จาก test A | ลองรัน test เดี่ยวๆ |
| **Environment** | network, CPU ช้าใน CI, timezone, ขนาดจอ | `--workers=16` บนเครื่องช้า |
| **Locator** | match หลาย element, ข้อความเปลี่ยน | ปุ่ม "Start" vs "Start progress" |
| **UI overlay** | toast/menu/modal บัง | hover menu ค้าง (`/lab` card 6) |
| **External dependency** | third party ช้า/ล่ม | `/api/lab/flaky`, chaos `failureRate` |
| **Product bug จริง** | race condition ในระบบ | สั่งซื้อพร้อมกัน |

> 💡 บางครั้ง "flaky" คือ **บั๊กจริงของระบบ** (race condition) — อย่ารีบโทษ test

### Test แดงแล้วผิดที่ใคร — ถาม 3 ข้อตามลำดับ

(แนวปฏิบัติของหลักสูตร) ตอบให้ได้ก่อนแตะโค้ด

| ลำดับ | คำถาม | ถ้าใช่ | หลักฐาน |
|---|---|---|---|
| 1 | ระบบทำผิดจาก requirement ไหม | **Product defect** — เขียน bug report ห้ามแก้ test ให้ผ่าน | ทำด้วยมือแล้วผิดเหมือนกัน · response ไม่ตรง spec |
| 2 | ระบบถูก แต่ test คาดหวังผิดหรือไม่นิ่ง | **Test defect** — แก้ test | แดงเฉพาะตอนรันขนาน · locator ตรงหลายตัว |
| 3 | ทั้งสองถูก แต่สภาพแวดล้อมไม่พร้อม | **Environment defect** — แก้ที่ environment | 5xx หรือ timeout · ข้อมูลตั้งต้นหาย · แดงหลายตัวพร้อมกัน |

ต้องเริ่มจากระบบก่อน เพราะถ้าโทษ test ก่อน บั๊กจริงจะถูกกลบ

## 📖 3. Wait strategy
| ❌ ไม่ควร | ✅ ควร |
|---|---|
| `sleep(5)` / `waitForTimeout` / `Sleep 5s` | web-first assertion (`toHaveText`, `Get Text ==`) |
| `isVisible()` แล้ว `if` | `expect(locator).toBeVisible()` |
| เพิ่ม timeout ทั้ง suite | เพิ่มเฉพาะจุดที่ช้าโดยธรรมชาติ (`{ timeout: 10_000 }`) |
| poll เองด้วย loop | `expect.poll`, `Wait For Condition`, `Wait Until Keyword Succeeds` |
| รอ "network idle" ทั่วไป | รอ **response ที่เจาะจง** (`waitForResponse('**/api/cart/quote')`) |
| อ่านค่าครั้งเดียว | assertion ที่ retry |

## 📖 4. Debugging toolkit
**Playwright**
- `trace.zip` → `npx playwright show-trace` (DOM ทุก step, network, console, source)
- `--headed --workers=1 --debug`, `page.pause()`, UI mode
- `--repeat-each=20 -g "<test>"` ทำให้ flaky โผล่
- `--workers=1` ผ่าน แต่ parallel fail → **ปัญหาข้อมูล/isolation**
- รันเฉพาะ test เดียวผ่าน แต่ทั้งไฟล์ fail → **order dependency**

**Robot**
- `log.html` + screenshot อัตโนมัติ (`run_on_failure`) · `--loglevel DEBUG/TRACE` · `Set Browser Timeout` · tracing ของ Browser library (`tracing=retain-on-failure` ใน `New Context`)

**ทั่วไป**: HAR, server log (เช่น ShopLab console), timestamp ของ request เทียบกับ action

**เป้าหมาย: อ่านรายงานแล้วรู้สาเหตุโดยไม่ต้องรันซ้ำ** (แนวปฏิบัติของหลักสูตร)
- ข้อความใน assertion บอกบริบท และแนบ response body เมื่อ status ไม่ตรง
- บันทึก id ของข้อมูลที่ test สร้าง เช่น เลข order เพื่อใช้ค้นใน log ของ server
- บันทึก seed ของข้อมูลสุ่ม (M16 §3) เพื่อสร้างข้อมูลเดิมได้

### หลักฐานจาก console และ network
test ดูเฉพาะจุดที่เราสั่งให้ดู แต่ browser เห็นมากกว่านั้น หน้าอาจแสดงผลถูกทุกช่องทั้งที่มี JavaScript error อยู่ข้างหลัง Playwright ส่งสัญญาณมาให้ 4 ทาง (REF-217)

| Event บน `context` | เกิดเมื่อ | เข้าใจผิดบ่อย |
|---|---|---|
| `console` | หน้าเขียน log กรองด้วย `type() === 'error'` | Chromium เขียน error เองทุกครั้งที่ได้ 4xx แม้เป็นผลที่ออกแบบไว้ |
| `weberror` | JavaScript มี exception ที่ไม่มีใครจับ | ไม่ใช่ `console.error` คนละ event กัน |
| `requestfailed` | request **ไม่ได้คำตอบเลย** เช่น ต่อไม่ติดหรือ timeout | 404 และ 503 **ไม่เข้า** event นี้ เพราะนับว่าได้คำตอบแล้ว |
| `response` | ได้คำตอบ | ต้องเช็ค `status() >= 500` เอง |

ฟังที่ `context` ไม่ใช่ที่ `page` เพื่อให้ครอบคลุม popup และแท็บใหม่ด้วย

**ตัวอย่างจริง:** fixture [`src/fixtures/evidence.ts`](../../tests/playwright/src/fixtures/evidence.ts) เก็บทั้ง 4 ทาง แนบเป็น `page-problems.json` ในรายงาน และทำให้ test ล้มตอนท้ายถ้าพบสิ่งที่ไม่ควรมี
```ts
import { test, expect } from '../../src/fixtures/evidence';   // เปลี่ยนแค่บรรทัด import

test('catalog', async ({ catalogPage }) => { /* ไม่ต้องเพิ่ม assertion */ });

test('แสดงข้อความเมื่อ server ล่ม', async ({ page, allowProblem }) => {
  allowProblem(/^http-5xx GET 503/);        // ประกาศล่วงหน้าว่าตั้งใจให้เกิด
  await page.route('**/api/products?*', (route) => route.fulfill({ status: 503 }));
});
```

**อะไรควรทำให้ test แดง** เราลองกับ UI test 51 ตัวของ ShopLab ซึ่งทุกตัวผ่านอยู่แล้ว
| นโยบาย | ล้ม | ที่ล้มคืออะไร |
|---|---|---|
| console error ทุกบรรทัดทำให้แดง | 29 จาก 51 | 4xx ที่ออกแบบไว้ทั้งหมด เช่น ผู้ที่ยังไม่ login ได้ 401 ไม่มีบั๊กจริงเลย |
| เก็บบรรทัด `Failed to load resource` เป็นหลักฐานเท่านั้น ที่เหลือทำให้แดง | 1 จาก 51 | test ที่จงใจจำลอง 503 ซึ่งควรประกาศด้วย `allowProblem` |

นโยบายแรกดูเข้มกว่า แต่ทีมจะปิดมันทิ้งภายในไม่กี่วัน **สัญญาณที่แดงโดยไม่มีบั๊กสอนให้คนเลิกอ่าน** ให้วัดแบบนี้กับระบบของคุณก่อนเปิดใช้

**ตัวตรวจต้องพิสูจน์ว่าแดงเป็น:** [`page-evidence.spec.ts`](../../tests/playwright/tests/ui/page-evidence.spec.ts) มี test ที่จงใจสร้าง 503, การเชื่อมต่อหลุด และ exception แล้วตรวจว่าเก็บได้ครบ ถ้าลบบรรทัด `allowProblem` ทั้งสามตัวจะแดง

- ไม่อยากสร้าง fixture: `page.consoleMessages()` และ `page.pageErrors()` (Playwright 1.56+) คืนรายการล่าสุดไม่เกิน 200 รายการ (REF-217)
- Robot: `Get Console Log` และ `Get Page Errors` ของ Browser library · assertion ของสองตัวนี้ตัดสินทันที **ไม่ retry** จึงต้องรอให้หน้าทำงานเสร็จก่อน (REF-213)
- ไฟล์หลักฐานอาจมี token หรือข้อมูลลูกค้าใน URL ให้ตรวจก่อนแนบไปกับ ticket

## 📖 5. กระบวนการจัดการ flaky (Quarantine)
```
พบ flaky ─▶ สร้าง ticket (owner, หลักฐาน trace) ─▶ tag @flaky / [Tags] flaky
   ─▶ ย้ายออกจาก gate (ยังรันแยก รายงานผล) ─▶ แก้ root cause ภายใน SLA (เช่น 5 วันทำการ)
   ─▶ ผ่าน --repeat-each=50 ─▶ นำกลับเข้า suite หลัก
```
- **Retry policy:** `retries: 1` ใน CI ได้ — แต่ต้อง **รายงาน test ที่ "flaky" (ผ่านหลัง retry)** ใน report และติดตามแนวโน้ม ไม่ใช่ซ่อน
- Robot: `--rerunfailed` + `rebot --merge` / `--skiponfailure flaky`

**ทบทวน suite เป็นรอบ** เช่น ทุกไตรมาส (แนวปฏิบัติของหลักสูตร): test ใดไม่เคยล้มและไม่ผูกกับความเสี่ยงใด · ใดซ้ำกันข้ามชั้น · ใดช้าที่สุด — ผลที่ได้คือการลบ รวม หรือย้ายชั้น ไม่ใช่เพิ่มเสมอไป

## 📖 6. Case studies จากการสร้าง reference framework
| อาการ | สาเหตุ | การแก้ |
|---|---|---|
| `toBeDisabled()` หา element ไม่เจอระหว่าง login ช้า | accessible name ของปุ่มเปลี่ยนเป็น "Signing in…" | ใช้ `getByTestId('login-button')` |
| right-click timeout "subtree intercepts pointer events" | เมนู hover เปิดค้างจาก `:focus-within` | แอป blur ตัวเลือกหลังคลิก + test ย้ายเมาส์ออก |
| catalog เห็น 29 แทน 28 แบบสุ่ม | admin test สร้างสินค้าพร้อมกัน | แยก project `ui-admin` รันหลัง |
| Robot Drag And Drop ไม่ทำงาน | keyword ใช้ mouse coordinate ไม่ auto-scroll | `Scroll To Element` ก่อน + `steps=10` |
| Newman 401 test ได้ 200 | cookie jar ส่ง cookie จาก login | `disableCookies` |
| pabot fail 44/44 | ไม่ได้ activate venv | activate ก่อนรัน |
| Robot job บน GitHub Actions แดงรอบแรก เขียวรอบสอง (โค้ดเหมือนกัน) — `Valid Customer Can Log In And Out` ล้มด้วย `waitForNavigation timeout` | `Click` แล้วค่อย `Wait For Navigation` — บนเครื่องช้า/โหลดสูง หน้าเปลี่ยนเสร็จก่อนเริ่มรอ จึงรอการเปลี่ยนหน้าที่ผ่านไปแล้ว (race: **เริ่มรอหลัง action**) | ใช้ assertion ที่ retry: `Get Url    ==    ${BASE_URL}/login` · พิสูจน์ซ้ำได้ด้วย `pabot --processes 8`: ก่อนแก้ล้ม 2/2 รอบ, หลังแก้ผ่าน 44/44 สามรอบ |
| `Cancelling An Order Restores Stock` ได้ `7 != 8` เฉพาะเมื่อรันด้วย pabot | test ที่เพิ่มใหม่สั่งซื้อ BOOK-002 พร้อมกับ test ที่กำลังนับสต็อกของ BOOK-002 | test ใหม่เปลี่ยนไปใช้สินค้าที่ไม่มีใครนับสต็อก · **test ใหม่ที่ผ่านเมื่อรันเดี่ยวอาจทำให้ test เก่า flaky** จึงต้องรันทั้งชุดแบบขนานก่อน merge |

---

## 🧪 Lab 17.1 — Flaky hunting (60 นาที)
1. ตั้ง chaos `{"latencyMs": 1500}` → รัน `npx playwright test --project=ui` · test ไหน fail? เพราะ timeout หรือ logic?
2. ตั้ง `{"failureRate": 0.3}` → รัน catalog tests `--repeat-each=5` · อธิบายผล · ควรแก้ที่ test หรือที่ระบบ?
3. รีเซ็ต config

## 🧪 Lab 17.2 — Fix the flaky (60 นาที)
ไฟล์โจทย์: [`tests/playwright/tests/exercises/flaky.spec.ts`](../../tests/playwright/tests/exercises/flaky.spec.ts) — 6 tests ซึ่งแต่ละตัวมีสาเหตุต่างกัน (sleep, อ่านค่าครั้งเดียว, ข้อมูลร่วม, locator กว้าง, overlay, dependency ภายนอก/order) **บั๊กอยู่ที่ตัว test ไม่ใช่ที่ ShopLab**
```bash
cd tests/playwright
# PowerShell: $env:EXERCISES="1"   (bash: export EXERCISES=1)
npx playwright test tests/exercises/flaky.spec.ts --project=exercises --repeat-each=20 --workers=8
```
Test 1–2 ถูกทำให้ช้าแบบ **ทำซ้ำได้** ตาม `testInfo.repeatEachIndex` (รอบที่ 0 = ไม่ช้า → "รันที่เครื่องฉันผ่าน") · **เป้าหมาย:** ทั้ง 6 ตัวผ่าน 20/20 โดย **ไม่เพิ่ม timeout และไม่ลบ assertion** · เฉลยสำหรับผู้สอน: `flaky.solution.spec.ts` + [instructor/exercise-keys.md](../instructor/exercise-keys.md)

## 🧪 Lab 17.3 — Quarantine policy (30 นาที)
เขียนนโยบาย flaky test 1 หน้าสำหรับทีม: นิยาม, การตรวจจับ, SLA, owner, metrics · ส่วน "การตรวจจับ" วัดเป็นอัตราพร้อมช่วงความเชื่อมั่นได้ตาม [Robot Workbook 8.5](../exercises/robot/workbook.md#85-วัด-flaky-เป็นตัวเลข-ไม่ใช่ความรู้สึก)

## 🧪 Lab 17.4 — เก็บหลักฐานจาก console และ network (ส่วนเสริม ~45 นาที)
1. รัน `npx playwright test page-evidence --project=ui` แล้วเปิด `page-problems.json` ในรายงาน
2. ลบบรรทัด `allowProblem` ทีละตัว ดูข้อความ error แล้วเขียนว่าแต่ละตัวบอกอะไร
3. เปลี่ยนนโยบายใน `isDefectSignal` ให้ทุก console error ทำให้แดง แล้วให้ spec ของคุณเองอย่างน้อย 10 test ใช้ fixture นี้ นับว่าล้มกี่ตัว และกี่ตัวเป็นบั๊กจริง
4. เขียนนโยบายของทีม 5 บรรทัด: อะไรทำให้แดง อะไรเก็บเป็นหลักฐาน ใครเพิ่มข้อยกเว้นได้

**ส่งมอบ:** ตารางจากข้อ 3 และนโยบายจากข้อ 4

---

## ✅ Check Your Understanding
1. test ผ่านเมื่อ `--workers=1` แต่ fail เมื่อ parallel — สงสัยอะไรก่อน?
2. ทำไม retry อย่างเดียวไม่ใช่การแก้ flaky?
3. ทางเลือกของ `waitForTimeout(3000)` หลังกด Apply coupon คืออะไร?
4. เมื่อไร flaky test เป็นสัญญาณของบั๊กในระบบ?
5. ดัก `requestfailed` ไว้แล้ว แต่ตอน API ตอบ 503 ไม่มีอะไรถูกเก็บ เพราะอะไร?

<details><summary>เฉลย</summary>

1. ข้อมูลร่วมกัน/isolation หรือทรัพยากรร่วม (port, ไฟล์, account)
2. ซ่อนปัญหา ทำให้ suite ช้าลง และอาจซ่อนบั๊กจริงที่เกิดเป็นครั้งคราว (race condition)
3. `waitForResponse('**/api/cart/quote')` พร้อมคลิก หรือ `expect(total).toHaveText(...)`
4. เมื่อ fail ตอน concurrency/timing ที่ผู้ใช้ทำได้จริง เช่น กดซ้ำเร็ว, สองแท็บ, ระบบช้า — ผู้ใช้จริงก็จะเจอ
5. 503 เป็นคำตอบ HTTP ที่ได้รับครบ จึงเป็น `response` ไม่ใช่ `requestfailed` ต้องดัก `response` แล้วเช็ค status
</details>

## 📋 Skills Checklist
- [ ] วัด flaky rate และใช้ `--repeat-each` ได้
- [ ] จำแนกสาเหตุ flaky ได้ 6 หมวด
- [ ] ไม่มี fixed sleep ในโค้ดตัวเอง
- [ ] ใช้ trace viewer/log.html หา root cause ได้
- [ ] เก็บ console/network error อัตโนมัติ พร้อมนโยบายว่าอะไรทำให้แดง

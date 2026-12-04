# ✍️ Playwright — ไฟล์เริ่มต้นของแบบฝึก (starter) และเฉลย

ไฟล์ `*.spec.ts` ที่เป็นของผู้เรียน **ตั้งใจให้ผิด** (flaky, refactor kata, `TODO`) จึงไม่รวมในการรันปกติ — ต้องเปิดด้วย `EXERCISES=1` (project `exercises` ใน `playwright.config.ts`)

| ไฟล์ | บทบาท | แบบฝึก | คำสั่ง |
|---|---|---|---|
| `flaky.spec.ts` | ✍️ starter | Lab 17.2 — 6 test, 6 สาเหตุ | `npm run test:exercises:flaky` |
| `flaky.solution.spec.ts` | 🔑 ⚠️ เฉลย | Lab 17.2 | `npm run test:exercises:solutions` |
| `bad-checkout.spec.ts` | ✍️ starter | Lab 15.4 — refactor kata (เขียวแต่เขียนไม่ดี) | `npm run test:exercises:kata` |
| `sa2-locators.spec.ts` | ✍️ starter | SA2 ส่วน A — แทนที่ `page.locator('TODO')` | `npx cross-env EXERCISES=1 playwright test tests/exercises/sa2-locators.spec.ts --project=exercises` |
| `sa2-locators.solution.spec.ts` | 🔑 ⚠️ เฉลย | SA2 ส่วน A | คำสั่งเดียวกัน เปลี่ยนชื่อไฟล์ |
| `sa2-challenge.ts` | ⚙️ ตัวตรวจ — **ห้ามแก้** | SA2 | (ถูกเรียกโดยสองไฟล์ข้างบน) |

โจทย์อยู่ที่ [docs/exercises/playwright/](../../../../docs/exercises/playwright/README.md) · เฉลยของผู้สอนที่ [docs/instructor/](../../../../docs/instructor/README.md)

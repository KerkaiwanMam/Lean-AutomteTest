# 📦 Playwright — Reference suite (ตัวอย่างให้อ่าน ไม่ใช่แบบฝึก)

suite ชุดนี้เขียนให้ **ผ่านและเป็นต้นแบบ** — ผู้เรียนอ่านเพื่อเรียนรู้ (M09, M10, M13, M15) และ CI รันทุก push บางไฟล์เป็นเฉลยอ้างอิงของ Lab ด้วย (ระบุในตาราง)

| โฟลเดอร์ | project | ทดสอบอะไร |
|---|---|---|
| `api/` | `api` | ShopLab API: products, cart/orders, security |
| `ui/` | `ui`, `ui-admin` | ShopLab UI: auth, catalog, cart/pricing, checkout, registration, admin · `file-interface.admin.spec.ts` = ตัวอย่างอ้างอิงของ Lab 01b.3 (CSV import/export) |
| `lab/`, `a11y/` | `ui` | Elements Lab และ accessibility ของ ShopLab |
| `ui/page-evidence.spec.ts` | `ui` | เก็บ console และ network error เป็นหลักฐาน (M17 §4) |
| `loanlab/` | `loanlab` | LoanLab: ชำระ, reverse, สิทธิ์, UI, accessibility |
| `loanlab-eod/` | `loanlab-eod` | LoanLab EOD — รันหลัง `loanlab` และแบบอนุกรม เพราะแก้ business date ของทั้งระบบ |
| `visual/` | (เปิดด้วย `VISUAL=1`) | visual regression |
| `exercises/` | (เปิดด้วย `EXERCISES=1`) | ✍️ **ไฟล์เริ่มต้นของแบบฝึก** ไม่ใช่ reference — ดู [exercises/README.md](exercises/README.md) |

โค้ดที่ test ใช้ร่วม (page objects, API client, fixtures) อยู่ที่ `../src/` · เอกสารโจทย์อยู่ที่ [docs/exercises/playwright/](../../../docs/exercises/playwright/README.md)

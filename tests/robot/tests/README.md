# 📦 Robot Framework — Reference suite (ตัวอย่างให้อ่าน ไม่ใช่แบบฝึก)

suite ชุดนี้เขียนให้ **ผ่านและเป็นต้นแบบ** — ผู้เรียนอ่านเพื่อเรียนรู้โครงสร้าง (M11, M12, M15) และใช้เป็นเป้าของ Lab ที่ให้ review (Lab 4.3, 15.1, SA4) ห้ามแก้ให้พังเพื่อทำแบบฝึก
ชุดนี้ถูกรันโดย `robot tests` และ CI

| โฟลเดอร์ | ทดสอบอะไร | เครื่องมือ |
|---|---|---|
| `ui/` | login, catalog, cart/pricing, checkout (BDD), Elements Lab | Browser library |
| `api/` | products, orders | RequestsLibrary |
| `db/` | ตรวจฐานข้อมูลหลังทำรายการ | DatabaseLibrary |
| `loanlab/` | LoanLab: ชำระ, reverse, EOD (acceptance) | Browser + RequestsLibrary |
| `legacy/` | login ด้วย SeleniumLibrary (เทียบกับ Browser library) | SeleniumLibrary — ใช้ `--exclude legacy` ใน CI |

แบบฝึกและเฉลยอยู่ที่ [`../exercises/`](../exercises/README.md) และ [`../solutions/`](../solutions/README.md) · เอกสารโจทย์ที่ [docs/exercises/robot/](../../../docs/exercises/robot/README.md)

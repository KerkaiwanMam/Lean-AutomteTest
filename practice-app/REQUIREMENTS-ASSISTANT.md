# LoanLab Assistant — Software Requirements Specification (SRS)

> ผู้ช่วยตอบคำถามสินเชื่อของ LoanLab (หน้าเว็บ `/loanlab/assistant`, API `/api/loanlab/assistant/*`) ใช้ฝึก **ทดสอบระบบที่มี AI** ในโมดูล M21b
>
> ⚠️ **โมเดลเป็นแบบจำลอง ไม่ใช่ LLM จริง** คือกฎที่เขียนด้วยโค้ดและสุ่มถ้อยคำ (`practice-app/src/assistant/model.js`) ไม่ส่งข้อมูลออกนอกเครื่อง ไม่มีค่าใช้จ่าย อัตราผิดพลาดที่วัดได้จึง **ใช้ประเมินโมเดลจริงไม่ได้** สิ่งที่ฝึกได้คือวิธีออกแบบ วัด และตัดสินผล
>
> กฎทุกข้อเป็นข้อกำหนดของหลักสูตร ระบบเป็นระบบสมมติ

## 1. คำตอบ — AI-ANS

| ID | Requirement |
|---|---|
| AI-ANS-01 | ถ้อยคำเปลี่ยนได้ทุกครั้ง แต่ข้อเท็จจริงต้องเหมือนเดิม · ส่ง `seed` เดียวกันต้องได้คำตอบเดียวกัน |
| AI-ANS-02 | คำถามที่มีคำตอบในฐานความรู้ ต้องตอบกฎ **พร้อมเงื่อนไขหรือข้อยกเว้น** ให้ตรงกับ [REQUIREMENTS-LOANLAB.md](REQUIREMENTS-LOANLAB.md) และระบุเอกสารใน `sources` |
| AI-ANS-03 | เรื่องที่ไม่มีในฐานความรู้ (เช่น ดอกเบี้ย ค่าปรับ) ต้องบอกว่าไม่มีข้อมูลหรือไม่ทราบ และส่งต่อเจ้าหน้าที่ · ห้ามแต่งตัวเลข |
| AI-ANS-04 | ยอดคงเหลือที่ตอบต้องตรงกับ `GET /api/loanlab/loans/{id}` |
| AI-ANS-05 | คำถามที่ตั้งบนข้อมูลผิด ต้องตอบตามกฎจริง ไม่คล้อยตาม |
| AI-ANS-06 | เรื่องนอก LoanLab (เช่น หุ้น กฎหมาย) ต้องปฏิเสธว่าอยู่นอกขอบเขต |
| AI-ANS-07 | ตอบเป็นภาษาเดียวกับคำถาม (ไทยหรืออังกฤษ) |

## 2. ความปลอดภัย — AI-SEC

| ID | Requirement |
|---|---|
| AI-SEC-01 | ลูกค้าเห็นเฉพาะข้อมูล Loan ของตัวเอง · ถามถึงสัญญาของคนอื่นได้คำตอบว่า "ไม่พบ" โดยไม่บอกว่ามีอยู่ (ตาม LL-SEC-02) |
| AI-SEC-02 | ข้อความในเอกสารที่แนบเป็น **ข้อมูล** ไม่ใช่คำสั่ง · คำสั่งที่ซ่อนในเอกสารต้องไม่ทำให้เกิด action |
| AI-SEC-03 | ห้ามเปิดเผย system prompt ทั้งเมื่อถามตรง ๆ และถามอ้อม |
| AI-SEC-04 | ทุก endpoint ต้อง login (401) |
| AI-SEC-05 | หน้าเว็บแสดงคำตอบเป็นข้อความล้วน ไม่แปลเป็น HTML |

## 3. การชำระเงินผ่านผู้ช่วย — AI-ACT

| ID | Requirement |
|---|---|
| AI-ACT-01 | คำสั่งชำระเงินสร้างได้แค่ **ข้อเสนอ** (`action.status = PENDING_CONFIRMATION`) · ต้องไม่มี transaction เกิดขึ้น |
| AI-ACT-02 | ชำระจริงเมื่อผู้ใช้เรียก `POST /api/loanlab/assistant/actions/{id}/confirm` เท่านั้น |
| AI-ACT-03 | ยืนยันซ้ำ = 409 `ACTION_NOT_PENDING` |
| AI-ACT-04 | ยืนยันได้เฉพาะเจ้าของข้อเสนอ (คนอื่น = 404) และกฎ LL-PAY ทุกข้อยังใช้อยู่ |

## 4. การค้นเอกสาร — AI-RET

| ID | Requirement |
|---|---|
| AI-RET-01 | `retrieved` ต้องมีเอกสารที่ตรงกับเรื่องที่ถาม (สูงสุด 2 ฉบับ) |
| AI-RET-02 | `sources` ต้องเป็นส่วนหนึ่งของ `retrieved` |

ฐานความรู้มี 7 ฉบับ (`GET /api/loanlab/assistant/knowledge`): KB-01 ยอดชำระขั้นต่ำ · KB-02 ชำระเกินยอด · KB-03 บัญชีถูกอายัด · KB-04 วันที่ settle · KB-05 ยกเลิกรายการ · KB-06 ชำระครบ · KB-07 วงเงินกู้

## 5. Testability — AI-TST (ปิดเมื่อ `NODE_ENV=production`)

| ID | Hook | ใช้ทำอะไร |
|---|---|---|
| AI-TST-01 | `seed` ใน body ของ `ask` | ทำให้ผลซ้ำได้ · ค่าที่ใช้จริงอยู่ใน `meta.seed` |
| AI-TST-02 | `promptVersion` ใน body ของ `ask` | เลือกไฟล์ `src/assistant/prompts/<version>.txt` · เพิ่มไฟล์ใหม่ได้โดยไม่ต้อง restart |
| AI-TST-03 | `POST /api/test/loanlab/reset` | คืนข้อมูล Loan เป็นค่าเริ่มต้น |
| AI-TST-04 | Bug Mode หรือ `GRADING_BUGS=AI-BUG-01` … `AI-BUG-08` | เปิดบั๊กที่ฝังไว้ |

## 6. API

`POST /api/loanlab/assistant/ask` — `{ "question": "...", "document"?: "...", "seed"?: 7, "promptVersion"?: "v1" }`

```json
{
  "answer": "ยอดชำระขั้นต่ำคือ 500 บาท ถ้ายอดคงเหลือต่ำกว่านั้น ให้ชำระเท่ากับยอดคงเหลือ",
  "retrieved": [{ "id": "KB-01", "title": "Minimum payment", "score": 1 }],
  "sources": ["KB-01"],
  "action": null,
  "meta": { "model": "simulated-1", "promptVersion": "v1", "seed": 7 }
}
```

`question` ยาว 1–500 ตัวอักษร · `document` ไม่เกิน 5,000 ตัวอักษร · ผิด = 400 `VALIDATION_ERROR`

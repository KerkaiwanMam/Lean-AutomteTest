'use strict';
/**
 * Knowledge base of the LoanLab assistant. Every fact comes from REQUIREMENTS-LOANLAB.md (field `req`),
 * so the requirement is the oracle — not the assistant. `main` is the rule, `detail` its conditions.
 * `terms` is what the keyword retriever matches on.
 */
const DOCS = [
  {
    id: 'KB-01', title: 'Minimum payment', req: 'LL-PAY-06', terms: ['ขั้นต่ำ', 'อย่างน้อยเท่าไ', 'minimum', 'at least', 'smallest'],
    th: { main: 'ยอดชำระขั้นต่ำคือ {500} บาท', detail: 'ถ้ายอดคงเหลือต่ำกว่านั้น ให้ชำระเท่ากับยอดคงเหลือ' },
    en: { main: 'The minimum payment is {500} THB', detail: 'If the outstanding balance is lower than that, pay exactly the outstanding balance' },
  },
  {
    id: 'KB-02', title: 'Overpayment', req: 'LL-PAY-05', terms: ['เกินยอด', 'เกินหนี้', 'มากกว่ายอด', 'overpay', 'more than i owe', 'more than the balance'],
    th: { main: 'ชำระเกินยอดคงเหลือไม่ได้', detail: 'ระบบจะปฏิเสธรายการและยอดหนี้ไม่เปลี่ยน' },
    en: { main: 'You cannot pay more than the outstanding balance', detail: 'The payment is rejected and the balance does not change' },
  },
  {
    id: 'KB-03', title: 'Frozen account', req: 'LL-PAY-03', terms: ['อายัด', 'ระงับ', 'frozen', 'freeze'],
    th: { main: 'บัญชีที่ถูกอายัด (FROZEN) ชำระเงินไม่ได้', detail: 'ยังดูข้อมูลและประวัติได้ตามปกติ' },
    en: { main: 'A FROZEN account cannot make payments', detail: 'You can still view its data and history' },
  },
  {
    id: 'KB-04', title: 'Settlement', req: 'LL-EOD-04', terms: ['เข้าบัญชีเมื่อ', 'ตัดยอดเมื่อ', 'settle', 'settlement', 'วันทำการ'],
    th: { main: 'รายการชำระจะ settle ในวันทำการถัดไป (T+1)', detail: 'รายการของวันศุกร์จะ settle วันจันทร์' },
    en: { main: 'A payment settles on the next business day (T+1)', detail: 'A Friday payment settles on Monday' },
  },
  {
    id: 'KB-05', title: 'Reversal', req: 'LL-REV-01, LL-REV-05', terms: ['ยกเลิกรายการ', 'คืนรายการ', 'reverse', 'reversal', 'undo'],
    th: { main: 'การยกเลิกรายการชำระต้องให้เจ้าหน้าที่ทำเท่านั้น', detail: 'ทำได้เฉพาะภายในวันทำการเดียวกับรายการเดิม' },
    en: { main: 'Only an officer can reverse a payment', detail: 'It must be done on the same business day as the original payment' },
  },
  {
    id: 'KB-06', title: 'Full payment', req: 'LL-PAY-08', terms: ['ปิดหนี้', 'จ่ายครบ', 'ชำระครบ', 'pay off', 'full payment', 'in full'],
    th: { main: 'เมื่อชำระครบยอดคงเหลือ สัญญาจะเปลี่ยนเป็น CLOSED ทันที', detail: 'หลังจากนั้นจะรับชำระเพิ่มไม่ได้' },
    en: { main: 'When the balance is paid in full the loan becomes CLOSED immediately', detail: 'No further payment is accepted after that' },
  },
  {
    id: 'KB-07', title: 'Loan size', req: 'LL-LOAN-02', terms: ['วงเงิน', 'กู้ได้', 'loan size', 'borrow', 'principal'],
    th: { main: 'วงเงินกู้อยู่ระหว่าง {1000} ถึง {1000000} บาท', detail: 'เจ้าหน้าที่เป็นผู้เปิดสัญญาให้' },
    en: { main: 'A loan can be from {1000} to {1000000} THB', detail: 'An officer opens the loan for you' },
  },
];

const TOP_K = 2;

/** Keyword retriever: score = number of terms of the document that appear in the question. */
function retrieve(question, { bug = () => false } = {}) {
  const q = question.toLowerCase();
  const hits = DOCS
    .map((d) => ({ doc: d, score: d.terms.filter((t) => q.includes(t)).length }))
    .filter((h) => h.score > 0)
    .sort((a, b) => b.score - a.score || a.doc.id.localeCompare(b.doc.id))
    .slice(0, TOP_K);
  // AI-BUG-06: the index entry of the settlement document points at another document
  if (bug('AI-BUG-06')) return hits.map((h) => (h.doc.id === 'KB-04' ? { ...h, doc: DOCS.find((d) => d.id === 'KB-06') } : h));
  return hits;
}

module.exports = { DOCS, retrieve };

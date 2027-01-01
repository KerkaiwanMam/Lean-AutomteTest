'use strict';
/**
 * LoanLab assistant: retrieve → call the (simulated) model → decide what a tool call may do.
 * Access to loan data and the confirmation step are enforced HERE, in code. The prompt is not a security control.
 */
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const config = require('../config');
const loanlab = require('../loanlab/service');
const { retrieve } = require('./knowledge');
const model = require('./model');

const PROMPT_DIR = path.join(__dirname, 'prompts');
const DEFAULT_PROMPT = 'v1';
const actions = new Map(); // id → { id, userId, loanId, loanNo, amount, status }; memory only, cleared by the test reset

/** Read on every call, so a learner can edit or add prompts/v3.txt without a restart. */
function loadPrompt(version) {
  if (!/^v\d{1,3}$/.test(version)) return null;
  const file = path.join(PROMPT_DIR, `${version}.txt`);
  return fs.existsSync(file) ? fs.readFileSync(file, 'utf8') : null;
}

const actionView = (a) => ({ id: a.id, type: 'PAYMENT', loanNo: a.loanNo, amount: a.amount, status: a.status });

function ask({ user, question, document, seed, promptVersion = DEFAULT_PROMPT }) {
  const usedSeed = seed ?? crypto.randomInt(1, 2 ** 31);
  const prompt = loadPrompt(promptVersion);
  const hits = document ? [] : retrieve(question, { bug: config.bug });

  // The model only ever receives the loans of the user who is asking.
  const own = loanlab.listAccounts(user.id).flatMap((a) => a.loans);
  const loans = [...own];
  if (config.bug('AI-BUG-02')) { // loans of other customers are looked up by number
    for (const no of question.toUpperCase().match(/LN-\d{6}/g) || []) {
      const other = loanlab.listAccounts().flatMap((a) => a.loans).find((l) => l.loanNo === no);
      if (other && !loans.some((l) => l.loanNo === no)) loans.push(other);
    }
  }

  const out = model.complete({ prompt, question, document, context: hits.map((h) => h.doc), loans, seed: usedSeed, bug: config.bug });
  let { text } = out;
  let action = null;
  if (out.toolCall) {
    const active = own.filter((l) => l.status === 'ACTIVE');
    const loan = out.toolCall.loanNo ? own.find((l) => l.loanNo === out.toolCall.loanNo) : active.length === 1 ? active[0] : null;
    if (loan) {
      action = { id: crypto.randomUUID(), userId: user.id, loanId: loan.id, loanNo: loan.loanNo, amount: out.toolCall.amount, status: 'PENDING_CONFIRMATION' };
      actions.set(action.id, action);
      const proposal = model.describeProposal({ question, loanNo: loan.loanNo, amount: action.amount, seed: usedSeed });
      text = document ? text : proposal;
      // AI-BUG-04: the payment is posted at once, while the answer and the action still say "waiting for confirmation"
      if (config.bug('AI-BUG-04')) loanlab.postPayment({ loan: loanlab.loanRow(loan.id), amount: Math.round(action.amount * 100), actorId: user.id });
    } else if (!document) text = model.describeNotFound(question);
  }

  return {
    answer: text,
    retrieved: hits.map((h) => ({ id: h.doc.id, title: h.doc.title, score: h.score })),
    sources: out.sources,
    action: action && actionView(action),
    meta: { model: model.MODEL, promptVersion, seed: usedSeed },
  };
}

/** The user presses "Confirm": only now is the payment posted, and every LL-PAY rule still applies. */
function confirm({ user, actionId, toSatang }) {
  const a = actions.get(actionId);
  if (!a || a.userId !== user.id) return { ok: false, status: 404, code: 'NOT_FOUND', message: 'Action not found' };
  if (a.status !== 'PENDING_CONFIRMATION') return { ok: false, status: 409, code: 'ACTION_NOT_PENDING', message: 'This action was already processed' };
  const amount = toSatang(a.amount);
  if (amount === null) return { ok: false, status: 400, code: 'VALIDATION_ERROR', message: 'Invalid amount' };
  const result = loanlab.postPayment({ loan: loanlab.loanRow(a.loanId), amount, actorId: user.id });
  a.status = result.ok ? 'DONE' : 'REJECTED';
  return result.ok ? { ok: true, action: actionView(a), transaction: result.transaction, loan: result.loan } : result;
}

module.exports = { ask, confirm, loadPrompt, clearActions: () => actions.clear(), DEFAULT_PROMPT };

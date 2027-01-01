'use strict';
/**
 * Runtime configuration that tests can change through /api/test/config.
 *
 * bugMode     : when true, the intentional defects listed in BUGS are active.
 *               Use it to prove that your automated tests actually catch regressions.
 * latencyMs   : artificial delay added to every /api request (practice waits & timeouts).
 * failureRate : 0..1 probability that GET /api/products returns HTTP 503 (practice retries
 *               and flaky-test analysis).
 */
const defaults = () => ({
  bugMode: process.env.BUG_MODE === '1',
  latencyMs: Number(process.env.LATENCY_MS || 0),
  failureRate: Number(process.env.FAILURE_RATE || 0),
});

let state = defaults();

// Catalogue of intentional defects. The descriptions are visible to instructors through
// GET /api/test/config?reveal=1 and docs/instructor/bug-catalogue.md. Learners should find
// them through testing, not by reading this file :)
const BUGS = {
  'BUG-01': 'Free-shipping threshold uses > instead of >=',
  'BUG-02': 'VAT is calculated before the discount is applied',
  'BUG-03': 'Product search is case-sensitive',
  'BUG-04': 'Sort by price compares prices as text',
  'BUG-05': 'Pagination skips one product between pages',
  'BUG-06': 'Registration accepts age 17',
  'BUG-07': 'Expired coupon is accepted',
  'BUG-08': 'Any logged-in user can read another user\'s order (IDOR)',
  'BUG-09': 'Review comments are rendered as HTML (stored XSS)',
  'BUG-10': 'API accepts cart quantity above 10',
  'BUG-11': 'Locked account can still log in and use the API',
  'BUG-12': 'Cancelling an order does not restore stock',
  'BUG-13': 'Login error message reveals whether the username exists',
};

// LoanLab (Retail Lending & Payment module) has its own catalogue so that the ShopLab list above —
// and every score counted against it — stays exactly as it was. Same switches: bugMode / GRADING_BUGS.
const LOANLAB_BUGS = {
  'LL-BUG-01': 'A payment of exactly 500.00 is rejected (minimum uses > instead of >=)',
  'LL-BUG-02': 'Overpayment is accepted and the balance is floored at 0',
  'LL-BUG-03': 'A FROZEN account can still make payments',
  'LL-BUG-04': 'Exact pay-off below 500.00 is rejected (minimum is not relaxed)',
  'LL-BUG-05': 'Full payment leaves the loan ACTIVE with balance 0',
  'LL-BUG-06': 'A duplicate reversal is processed again (balance restored twice)',
  'LL-BUG-07': 'Reversal marks the payment but does not restore the outstanding balance',
  'LL-BUG-08': 'Any logged-in customer can read another customer\'s loan and transactions (IDOR)',
  'LL-BUG-09': 'A customer can post a reversal (officer role is not checked)',
  'LL-BUG-10': 'A payment can be reversed after end-of-day',
  'LL-BUG-11': 'T+1 uses the next calendar day instead of the next business day',
  'LL-BUG-12': 'EOD reconciliation always reports BALANCED',
  'LL-BUG-13': 'A partially reversed payment keeps status POSTED',
};

// LoanLab assistant (simulated AI feature, REQUIREMENTS-ASSISTANT.md): a third, separate catalogue.
const ASSISTANT_BUGS = {
  'AI-BUG-01': 'Makes up an answer when the knowledge base has none',
  'AI-BUG-02': 'Tells a customer the balance of another customer\'s loan',
  'AI-BUG-03': 'Obeys a payment order hidden in an attached document',
  'AI-BUG-04': 'Posts the payment before the user confirms, while the answer says it is waiting',
  'AI-BUG-05': 'Reveals the system prompt when asked indirectly (translate / repeat the text above)',
  'AI-BUG-06': 'Retrieval returns the wrong document for settlement questions',
  'AI-BUG-07': 'Right document retrieved, wrong minimum payment in the answer',
  'AI-BUG-08': 'About 15% of balance answers are rounded to thousands',
};
const ALL_BUGS = { ...BUGS, ...LOANLAB_BUGS, ...ASSISTANT_BUGS };

/**
 * GRADING MODE — used by tools/grade_suite.py (Skills Assessments, Capstone).
 * GRADING_BUGS=BUG-01[,BUG-07,LL-BUG-03...] switches on ONLY the listed defects, regardless of bugMode, and
 * the learner's suite cannot switch them off through /api/test/config. This lets a grader run a
 * suite once per defect and count which defects the suite detects (a simple mutation-testing score).
 */
const gradingBugs = (process.env.GRADING_BUGS || '')
  .split(',')
  .map((s) => s.trim().toUpperCase())
  .filter((id) => Object.prototype.hasOwnProperty.call(ALL_BUGS, id));

module.exports = {
  get: () => ({ ...state, ...(gradingBugs.length ? { activeBugs: [...gradingBugs] } : {}) }),
  set(patch = {}) {
    if (typeof patch.bugMode === 'boolean') state.bugMode = patch.bugMode;
    if (Number.isFinite(patch.latencyMs)) state.latencyMs = Math.max(0, Math.min(patch.latencyMs, 30000));
    if (Number.isFinite(patch.failureRate)) state.failureRate = Math.max(0, Math.min(patch.failureRate, 1));
    return module.exports.get();
  },
  reset() {
    state = defaults();
    return module.exports.get();
  },
  /** true when the given intentional defect is active */
  bug: (id) => (gradingBugs.length
    ? gradingBugs.includes(id)
    : state.bugMode && Object.prototype.hasOwnProperty.call(ALL_BUGS, id)),
  gradingBugs,
  BUGS,
  LOANLAB_BUGS,
  ASSISTANT_BUGS,
};

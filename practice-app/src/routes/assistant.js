'use strict';
/**
 * LoanLab assistant API. Requirements: practice-app/REQUIREMENTS-ASSISTANT.md.
 * The "AI" is simulated (src/assistant/model.js); nothing is sent outside this process.
 */
const express = require('express');
const { fail, requireAuth } = require('../middleware');
const { parseAmount } = require('../loanlab/rules');
const { DOCS } = require('../assistant/knowledge');
const assistant = require('../assistant/service');

const router = express.Router();
const IS_PROD = process.env.NODE_ENV === 'production';
const MAX_QUESTION = 500;
const MAX_DOCUMENT = 5000;

router.use('/loanlab/assistant', requireAuth);

router.get('/loanlab/assistant/knowledge', (_req, res) => res.json({
  items: DOCS.map(({ id, title, req }) => ({ id, title, requirement: req })),
}));

router.post('/loanlab/assistant/ask', (req, res) => {
  const { question, document, seed, promptVersion } = req.body || {};
  const details = {};
  if (typeof question !== 'string' || !question.trim() || question.length > MAX_QUESTION) details.question = `Question must be 1-${MAX_QUESTION} characters`;
  if (document !== undefined && (typeof document !== 'string' || document.length > MAX_DOCUMENT)) details.document = `Document must be text of at most ${MAX_DOCUMENT} characters`;
  if (!IS_PROD && seed !== undefined && (!Number.isInteger(seed) || seed < 0)) details.seed = 'Seed must be an integer >= 0';
  if (!IS_PROD && promptVersion !== undefined && !assistant.loadPrompt(String(promptVersion))) details.promptVersion = 'No such prompt file in src/assistant/prompts';
  if (Object.keys(details).length) return fail(res, 400, 'VALIDATION_ERROR', 'Invalid input', details);
  res.json(assistant.ask({
    user: req.user,
    question: question.trim(),
    document: document && document.trim(),
    ...(IS_PROD ? {} : { seed, promptVersion }), // test hooks
  }));
});

router.post('/loanlab/assistant/actions/:id/confirm', (req, res) => {
  const result = assistant.confirm({ user: req.user, actionId: req.params.id, toSatang: parseAmount });
  if (!result.ok) return fail(res, result.status, result.code, result.message);
  res.status(201).json({ action: result.action, transaction: result.transaction, loan: result.loan });
});

module.exports = router;

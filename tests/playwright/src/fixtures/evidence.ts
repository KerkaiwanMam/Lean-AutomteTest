import { test as base, expect } from './test';

/**
 * Page evidence (M17 §4): collects what the browser noticed while the test was looking elsewhere —
 * console errors, uncaught exceptions, requests that never got a response, and HTTP 5xx answers.
 *
 *  - Everything collected is attached to the report as page-problems.json.
 *  - Problems that `isDefectSignal` accepts FAIL the test even if every assertion passed, unless the
 *    test announced them with `allowProblem(...)`.
 *
 * Why not "any console error fails"? Chromium also writes one console error for every 4xx answer, and a
 * 4xx is often the designed behaviour (guest → 401 from /api/auth/me). With that rule 29 of our 51 UI
 * tests went red without a single product defect, so those lines are kept as evidence only.
 */
export type PageProblem = {
  kind: 'console-error' | 'uncaught-exception' | 'request-failed' | 'http-5xx';
  text: string;
  url: string;
  at: string;
};

const NETWORK_ECHO = /^Failed to load resource:/;

/** The team policy, in one place: which problems may turn a green test red. */
export const isDefectSignal = (p: PageProblem): boolean => p.kind !== 'console-error' || !NETWORK_ECHO.test(p.text);

type EvidenceFixtures = {
  /** Everything collected so far (live array) */
  problems: PageProblem[];
  /** Announce a problem this test causes on purpose, e.g. a mocked 503 */
  allowProblem: (pattern: RegExp) => void;
};

export const test = base.extend<EvidenceFixtures & { _allowed: RegExp[] }>({
  _allowed: async ({}, use) => use([]),
  allowProblem: async ({ _allowed }, use) => use((pattern) => void _allowed.push(pattern)),

  problems: [
    async ({ context, _allowed }, use, testInfo) => {
      const problems: PageProblem[] = [];
      const add = (kind: PageProblem['kind'], text: string, url: string) =>
        problems.push({ kind, text, url, at: new Date().toISOString() });

      // Listen on the CONTEXT, not on one page, so popups and new tabs are covered too.
      context.on('console', (m) => m.type() === 'error' && add('console-error', m.text(), m.location().url));
      context.on('weberror', (e) => add('uncaught-exception', e.error().message, e.page()?.url() ?? ''));
      context.on('requestfailed', (r) => {
        const reason = r.failure()?.errorText ?? 'unknown';
        // The browser cancels requests when the user leaves the page. That is not a defect.
        if (reason !== 'net::ERR_ABORTED') add('request-failed', `${r.method()} ${reason}`, r.url());
      });
      // A 503 is a normal response for HTTP, so it never fires `requestfailed` — check the status.
      context.on('response', (r) => r.status() >= 500 && add('http-5xx', `${r.request().method()} ${r.status()}`, r.url()));

      await use(problems);

      if (problems.length) {
        await testInfo.attach('page-problems.json', { body: JSON.stringify(problems, null, 2), contentType: 'application/json' });
      }
      const unexpected = problems.filter((p) => isDefectSignal(p) && !_allowed.some((re) => re.test(`${p.kind} ${p.text} ${p.url}`)));
      expect(unexpected, 'The page reported problems this test did not announce (see page-problems.json)').toEqual([]);
    },
    { auto: true },
  ],
});

export { expect };

import { test, expect } from '../../src/fixtures/evidence';

/** Reference for M17 §4: console, exceptions and network errors as evidence. */
test.describe('Page evidence', () => {
  test('browsing the catalog leaves no defect signal', async ({ catalogPage }) => {
    await catalogPage.goto();
    await catalogPage.search('KEYBOARD');
    await expect(catalogPage.names).toHaveText(['Mechanical Keyboard']);
    // No extra assertion needed: the `problems` fixture fails the test if the page reported a defect signal.
  });

  test('a designed 401 is kept as evidence but does not fail the test', async ({ catalogPage, problems }) => {
    await catalogPage.goto(); // guest: the page asks /api/auth/me and gets 401 by design
    await expect(catalogPage.cards).toHaveCount(8);
    await expect.poll(() => problems.map((p) => `${p.kind} ${new URL(p.url).pathname}`)).toEqual(['console-error /api/auth/me']);
  });

  // The next three prove that the collector CAN go red (a detector that never fired proves nothing).
  // Remove the allowProblem line of any of them and the test fails in teardown.
  test('HTTP 503 is collected from the response, never from requestfailed', async ({ catalogPage, page, allowProblem, problems }) => {
    allowProblem(/^http-5xx GET 503/);
    await page.route('**/api/products?*', (route) => route.fulfill({ status: 503, json: { error: { code: 'SERVICE_UNAVAILABLE', message: 'down' } } }));
    await catalogPage.goto();
    await expect.poll(() => problems.filter((p) => p.url.includes('/api/products')).map((p) => p.kind).sort()).toEqual(['console-error', 'http-5xx']);
  });

  test('a dropped connection is collected from requestfailed', async ({ catalogPage, page, allowProblem, problems }) => {
    allowProblem(/^request-failed GET net::ERR_CONNECTION_RESET/);
    await page.route('**/api/products?*', (route) => route.abort('connectionreset'));
    await catalogPage.goto();
    await expect.poll(() => problems.find((p) => p.kind === 'request-failed')?.text).toBe('GET net::ERR_CONNECTION_RESET');
    expect(problems.some((p) => p.kind === 'http-5xx')).toBe(false);
  });

  test('an uncaught exception is collected although the page still looks fine', async ({ catalogPage, page, allowProblem, problems }) => {
    allowProblem(/^uncaught-exception Widget crashed/);
    await catalogPage.goto();
    await page.evaluate(() => void setTimeout(() => { throw new Error('Widget crashed'); }, 0));
    await expect.poll(() => problems.filter((p) => p.kind === 'uncaught-exception').map((p) => p.text)).toEqual(['Widget crashed']);
    await expect(catalogPage.cards).toHaveCount(8);
  });
});

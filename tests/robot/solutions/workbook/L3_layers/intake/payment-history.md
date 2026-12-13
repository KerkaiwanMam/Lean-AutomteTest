# Intake: LoanLab Payment History (Workbook 3.8 worked example)

> Template: `docs/templates/new-screen-intake.md`. Filled in 2026-12-13 by reading
> `practice-app/public/loanlab/history.html`, `practice-app/REQUIREMENTS-LOANLAB.md` and the API in
> `practice-app/src/routes/loanlab.js`, then checked against the running app.

## 1. Screen
| Field | Answer |
|---|---|
| Name / URL | Payment History — `/loanlab/history?loanId=<id>` |
| Who can open it | The customer who owns the loan (another customer gets "Loan not found"); officers too. Test logs in through the API and puts the token cookie in the browser (`Log In With Token`) |
| Owner | LoanLab team |
| Out of scope | Officer view of other customers' loans (covered by API test 4.2 `A Customer Cannot Read Another Customer's Loan`) |

## 2. Data
| Field | Answer |
|---|---|
| Data needed | One loan with at least: a payment still POSTED, a payment PARTIALLY_REVERSED and its REVERSAL row |
| How it is created | API: `Create Test User` → `Login Via API` → `Create Loan For Customer` (test hook) → `Pay Loan Via API` ×2 → `Login As Officer` → `Reverse Payment Via API` (400 of the first) |
| Sharing | All tests of 3.8 only read and filter → one loan for the suite (Suite Setup). A test that pays or reverses builds its own loan |
| Values that change | Loan number and transaction references are generated → read them from the API responses (`${LOAN}[loanNo]`, `[transaction][ref]`), never hard-code |

## 3. Elements
| Element | Stable attribute | Fallback | Changes on load? |
|---|---|---|---|
| Loan number / outstanding | `data-testid=loan-no` / `outstanding` | — | no |
| Type / Status filter | `data-testid=type-filter` / `status-filter` (native `<select>`) | label "Type" / "Status" | no |
| Rows | `data-testid=txn-row`, cells `txn-ref`, `txn-type`, `txn-amount`, `txn-status`, `txn-business-date`, `txn-settlement`, `txn-balance-after` | — | rows are re-created on every filter change |
| Empty message | `data-testid=no-transactions` | — | no |
| Load error | `data-testid=load-error` | — | no |

## 4. Signals
| Moment | Signal | If none |
|---|---|---|
| First load finished | `loan-no` becomes visible (the line is hidden until the API answers) | — |
| After a filter change | **none** — no spinner, no `aria-busy`, rows are replaced when the answer arrives | Wait for the expected rows with a timeout (`History Column Should Be` uses `Wait Until Keyword Succeeds`). Measured: with 600 ms API latency (`/api/test/config`) the version without this wait failed the filter test; with it, 4/4 passed |
| Error state | `load-error` visible | — |

## 5. Formats
| Field | Format | Source |
|---|---|---|
| Money | `฿6,900.00` (baht sign, thousands comma, 2 decimals) | `money()` in `practice-app/public/js/common.js` |
| Order | Newest first | API `ORDER BY t.id DESC` |
| Settlement | "Pending settlement" / "Settled on <date>" / "Not settled (reversed)" for payments, "—" for reversals | LL-RPT-04 in `REQUIREMENTS-LOANLAB.md` |

## 6. Risks and requests
| Risk | Request | Workaround |
|---|---|---|
| No signal after a filter change | Set `aria-busy="true"` on the table while loading | Wait for the expected result (section 4) |
| A filter that is already "All" does not fire `change`, so nothing reloads | — (correct behaviour) | Tests start from All/All in Test Setup and only check after a real change |

## 7. Test design choice
| Case | Choice | Why |
|---|---|---|
| List shows every transaction newest first | 1 test = 1 behaviour | own checks (summary, order) |
| A payment row shows money and settlement in the screen format | 1 test = 1 behaviour | checks one row by its reference |
| Filter combinations (4) | **1 test = 1 data set** (`[Template]`) | same steps, only the filter values and expected types change; one failing row does not hide the others |
| Filter with no matches | 1 test = 1 behaviour | different check (empty message, no rows) |

## 8. Framework impact — 4 places, `core/` untouched
| Place | New / changed |
|---|---|
| `locators/history_locators.resource` | new |
| `pages/history_keywords.resource` | new |
| `tests/L3_04_loanlab_history.robot` | new |
| `intake/payment-history.md` (this form) | new |

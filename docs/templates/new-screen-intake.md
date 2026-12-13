# New Screen Intake Form

> Fill this in **before** writing a locator for a screen the framework does not cover yet.
> Fifteen minutes here saves the "why does it fail only in CI" afternoon later. One form per screen;
> keep it next to the tests (e.g. `intake/<screen>.md`) and update it when the screen changes.
> Worked example: `tests/robot/solutions/workbook/L3_layers/intake/payment-history.md` (Workbook 3.8).

## 1. Screen
| Field | Answer |
|---|---|
| Name / URL | |
| Who can open it (role) and how the test logs in | |
| Owner to ask about changes (team, not a person's name in a public repo) | |
| Out of scope for automation (and why) | |

## 2. Data
| Field | Answer |
|---|---|
| What data the screen needs to show something worth checking | |
| How the test creates it (API / test hook / seed) — never through another screen under test | |
| Read-only tests can share one data set; which tests change data and must build their own | |
| Values that change on every run (dates, ids, references) and how the test learns them | |

## 3. Elements
| Element | Stable attribute (data-testid / id / label) | Fallback if none | Changes on every load? |
|---|---|---|---|
| | | | |

Rules: prefer `data-testid` → accessible name/label → a short relative XPath anchored on stable text.
An element with no stable attribute is a **request to the developers**, recorded in section 6.

## 4. Signals — "how do I know the screen is ready?"
| Moment | Signal the test waits for | If there is no signal |
|---|---|---|
| First load finished | | |
| After each user action (filter, save, paging) | | |
| Error state | | |

"Spinner not visible" is not a signal if the spinner appears after a delay (Workbook 5.6).
If there is no signal, the test waits for its **expected result** with a timeout, and section 6 gets a request.

## 5. Formats and rules shown on screen
| Field | Format (example) | Source of the rule (requirement id) |
|---|---|---|
| | | |

## 6. Risks and requests
| Risk / missing signal or attribute | Request to developers | Workaround until then |
|---|---|---|
| | | |

## 7. Test design choice
- [ ] **1 test = 1 behaviour** — the steps or checks differ between cases
- [ ] **1 test = 1 data set** (`[Template]`) — the steps are the same, only data changes; every row runs even if one fails
- Cases and the choice for each:

## 8. Framework impact (target: at most 4 places)
| Place | New / changed | Why |
|---|---|---|
| `locators/<screen>_locators.resource` | new | |
| `pages/<screen>_keywords.resource` | new | |
| `tests/<suite>.robot` | new | |
| this form | new | |

A change in `core/` for one screen is a warning sign: core knows nothing about screens.
If one is really needed, write why here and review it with the team first.

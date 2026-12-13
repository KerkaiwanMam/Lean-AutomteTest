# Robot Framework Cheat Sheet (RF 7 + Browser library)

## CLI
```bash
# ALWAYS activate the venv first (.venv\Scripts\Activate.ps1  |  source .venv/bin/activate)
robot --outputdir results tests
robot --include smoke --exclude legacy tests
robot -t "Locked Account Is Rejected" tests
robot -s "Cart Pricing" tests
robot --variable HEADLESS:False --variable BASE_URL:http://localhost:3001 tests
robot --rerunfailed results/output.xml --output rerun.xml tests
rebot --merge results/output.xml rerun.xml
robot --dryrun tests                                  # syntax/keyword check without running
pabot --processes 4 --variable RESET_DATA:False tests # parallel
pabot --testlevelsplit --processes 8 tests
```

## File skeleton
```robotframework
*** Settings ***
Documentation       ...
Resource            ../resources/common.resource
Library             Collections
Suite Setup         Open ShopLab Browser
Test Setup          New ShopLab Page    /
Test Teardown       Close Context
Test Tags           ui    smoke

*** Variables ***
${URL}              http://localhost:3000
@{LIST}             a    b    c
&{DICT}             key=value    other=2

*** Test Cases ***
My Test
    [Documentation]    ...
    [Tags]    REQ-PRC-03
    Keyword    arg1    arg2
    ${result}=    Other Keyword    named=value

*** Keywords ***
My Keyword
    [Arguments]    ${a}    ${b}=default
    RETURN    ${a}
```

## Variables & expressions
```robotframework
${USER}[username]           ${LIST}[0]          %{ENV_VAR}         ${{ 1 + 2 }}
${{ {"a": 1} }}             ${EMPTY}  ${NONE}  ${TRUE}  ${CURDIR}  ${TEMPDIR}
VAR    ${x}    value    scope=SUITE                                  # RF 7
IF    $coupon is not None    Apply Coupon    ${coupon}               # $var = real Python value
```

## Control flow
```robotframework
FOR    ${item}    IN    @{LIST}          FOR    ${i}    IN RANGE    1    5
    IF    '${item}' == 'b'    CONTINUE        Log    ${i}
END                                      END
TRY
    Click    id=popup-close
EXCEPT    *Timeout*    type=glob
    Log    no popup
FINALLY
    Log    done
END
WHILE    ${n} < 3    limit=10
    ...
END
Wait Until Keyword Succeeds    5x    500ms    Some Keyword
```

## Browser library
```robotframework
New Browser    chromium    headless=True    channel=chrome
New Context    baseURL=${URL}    locale=en-US    tracing=retain-on-failure
New Page       ${URL}/login
Go To          ${URL}/cart
Fill Text      id=username    customer
Fill Secret    id=password    $password            # not logged
Click          data-testid=login-button
Check Checkbox    data-testid=pay-card
Select Options By    data-testid=sort-select    value    price_asc
Upload File By Selector    id=files-input    ${CURDIR}/file.txt
Drag And Drop    id=task-1    data-testid=col-done    steps=10      # scroll into view first!
Scroll To Element    id=dnd
# assertions with auto-retry
Get Text           data-testid=summary-total    ==    ฿1,016.50
Get Text           data-testid=order-number    matches    ^SL-\\d{8}-\\d{4}$
Get Element Count  data-testid=product-card    ==    8
Get Url            contains    /login
Get Element States    data-testid=empty-state    contains    visible
Wait For Elements State    data-testid=loading    hidden
Wait For Condition    Text    data-testid=summary-total    !=    -
# promises (start waiting BEFORE the action)
${p}=    Promise To    Wait For Response    matcher=**/api/cart/quote
Click    data-testid=apply-coupon
Wait For    ${p}
${p}=    Promise To    Wait For Alert    action=accept    prompt_input=Robot
${p}=    Promise To Wait For Download
Switch Page    NEW
Add Cookie    sl_token    ${token}    url=${URL}
```
**Selectors:** `id=x` · `css=.a > .b` · `text=Login` · `"Exact text"` · `data-testid=x` · `xpath=//tr[2]` · chain `css=.card >> text=Add` · iframe `id=frame >>> id=field` · open shadow DOM pierced automatically

## RequestsLibrary
```robotframework
Create Session    api    ${URL}
${resp}=    POST On Session    api    /api/auth/login    json=${body}    expected_status=200
Update Session    api    headers=${{ {"Authorization": "Bearer " + $resp.json()["token"]} }}
${resp}=    GET On Session    api    /api/products    params=${params}    expected_status=any
Should Be Equal As Integers    ${resp.status_code}    200
${resp.json()}[items][0][sku]
```

## DatabaseLibrary
```robotframework
Connect To Database    sqlite3    database=${DB_PATH}    isolation_level=${None}
${rows}=    Query    SELECT status FROM orders WHERE order_no = '${no}'
Check Row Count    SELECT id FROM products WHERE stock < 0    ==    0
Disconnect From Database
```

## Custom Python keyword
```python
from robot.api.deco import keyword, library
@library(scope="GLOBAL", auto_keywords=False)
class MyLib:
    @keyword("Parse Money")
    def parse_money(self, text: str) -> float: ...
```

## Keyword naming contract
| Name starts with | Promise to the caller | Example in this repo |
|---|---|---|
| `Get ...` | returns the value, **fails** if not found | `Get Product Id By Sku` |
| `Find ...` | returns the value, or `${None}` if not found | `Find Product Id By Sku` (`Get` is built on it) |
| `Is ...` | returns `${True}`/`${False}`, changes nothing | `Is Group Expanded` (Workbook 5.6) |
| `Wait Until ...` | waits until true or fails at the timeout | `Wait Until Count Is Stable` |
| `... Should ...` | checks, fails with a message: what broke · evidence · what to check next | `Element Should Be Rendered` |

- One keyword = one sentence **without "and"**. "Fill the form and click and wait and capture" = 4 keywords + 1 that runs them in order.
- Comments answer **why**, not what: `# fill BOTH fields: the form keeps the previous value (Workbook 5.6)`.

## Robot Framework 7.x — features (each re-tested on RF 7.5.1)
```robotframework
VAR    ${shared}    value    scope=SUITE          # 7.0: replaces Set Suite Variable; visible in the next test
GROUP    Login                                     # 7.2: named block in log.html; variables stay usable after END
    VAR    ${session}    abc
END
VAR    ${count: int}    42                         # 7.3: typed variable — the space after ":" is required
VAR    @{ids: int}    1    2    3                  #      type of each ITEM
VAR    &{limits: str=int}    daily=100
VAR    ${token: Secret}    %{API_TOKEN}            # 7.4: hidden in output; must come from env/another variable
[Arguments]    ${a: int}    ${b: int}              # typed arguments: 'abc' fails early with "cannot be converted to integer"
```
`robot --output output.json` writes JSON results (7.2); read XML or JSON with `robot.api.ExecutionResult`.

**Traps (all reproduced on 7.5.1):**
| Written | Result | Instead |
|---|---|---|
| `VAR ${l: list[int]}    1 2 3` | `cannot be converted to list[int]: Invalid expression.` | `VAR @{l: int}    1    2    3` |
| `VAR ${v}    5` then `IF $v > 3` | `TypeError: '>' not supported between instances of 'str' and 'int'` | `VAR ${v: int}    5` |
| `VAR ${pw: Secret}    hunter2` | `Value must have type 'Secret', got string.` (on purpose) | take it from `%{ENV}` |
| `Evaluate    robot.utils.Secret('hunter2')` | passes — but `output.xml` keeps `<arg>robot.utils.Secret('hunter2')</arg>` | never build a Secret from a literal |
| `VAR ${t: Secret}    %{TOKEN=abc123}` | passes — the default `abc123` is written to `output.xml` as plain text | no real value as default; `Skip If` the variable is missing |

`Secret` hides the value in Robot's own output only — still check screenshots and library error messages before you share a log.

## Before upgrading Robot Framework
1. Read **Backwards incompatible changes** in the release notes of **every** version you skip, not only the latest.
2. Python version supported by the target version.
3. Scripts that parse `output.xml` themselves — 7.0 renamed `starttime`/`endtime` to `start`/`elapsed`; `xml.etree` cannot read `output.json` at all. Prefer `robot.api.ExecutionResult`.
4. `pip check`, then `robot --dryrun` (it does not run keywords — see Workbook 5.4).
5. Run the same suite on the old and new version and compare results test by test.
6. Since 7.1 `VAR` logs the assigned value — use `--max-assign-length` if values may be secret.
7. Deprecated in 7.5: the built-in Testdoc tool and the Telnet library (use the external replacements).


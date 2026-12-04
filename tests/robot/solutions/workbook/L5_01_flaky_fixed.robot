*** Settings ***
Documentation       Workbook 5.1 — reference fix of exercises/L5_flaky.robot (handbook chapter 12).
...                 Cause → fix, one per starter test:
...                 1-2 "Add One Item" / "Cart Has One Item": test 2 needed test 1 to run first, once
...                     → every test arranges its own data on its own user (Test Setup).
...                 3 "Flaky Dependency Answers": one call to a dependency that fails every other call
...                     → poll a READ with a ceiling and say how many attempts it took.
...                 4 "Retry Until The Cart Has Two Items": Wait Until Keyword Succeeds repeated an ACTION
...                     with a side effect, so each retry added another item → act once, retry only the check,
...                     and make the action check-before-act.
...                 5 "Slow Endpoint Is Fast Enough": a 1 s client timeout for a call designed to take 1.5 s
...                     → the budget comes from the requirement, is named, and is explained.
...                 Proof: robot --randomize tests ... 5 runs green, and every test green when run alone (-t).
Resource            ../../resources/api/shoplab_api.resource
Test Setup          Fresh Customer
Test Tags           workbook    level5    api


*** Variables ***
# /api/lab/flaky fails every 2nd call by design: 3 attempts always reach a success.
${FLAKY_MAX_ATTEMPTS}       3
# The lab delay endpoint is asked for 1.5 s; 5 s is the agreed worst case for "slow but OK".
${SLOW_CALL_BUDGET}         5


*** Test Cases ***
Add One Item
    Add To Cart Via API    BOOK-002    1    alias=me
    Cart Quantity Should Be    1

Cart Has One Item
    Add To Cart Via API    BOOK-002    1    alias=me
    ${resp}=    GET On Session    me    /api/cart    expected_status=200
    Length Should Be    ${resp.json()}[items]    1

Flaky Dependency Answers
    VAR    ${status}    0
    VAR    ${attempt}    0
    WHILE    ${status} != 200    limit=${FLAKY_MAX_ATTEMPTS}
    ...    on_limit_message=/api/lab/flaky failed ${FLAKY_MAX_ATTEMPTS} times in a row — it is down, not flaky
        VAR    ${attempt}    ${{ ${attempt} + 1 }}
        ${resp}=    GET On Session    me    /api/lab/flaky    expected_status=anything
        VAR    ${status}    ${resp.status_code}
    END
    IF    ${attempt} > 1    Log    /api/lab/flaky needed ${attempt} attempts    level=WARN
    Should Be Equal    ${resp.json()}[message]    Flaky endpoint succeeded

Cart Reaches Two Items Without Retrying The Action
    Add To Cart Via API    BOOK-002    1    alias=me
    Ensure Cart Contains    HOME-005
    Wait Until Keyword Succeeds    5x    0.5s    Cart Quantity Should Be    2

Slow Endpoint Is Fast Enough
    ${resp}=    GET On Session    me    /api/lab/delay    params=ms=1500    timeout=${SLOW_CALL_BUDGET}
    Should Be Equal As Integers    ${resp.json()}[ms]    1500


*** Keywords ***
Fresh Customer
    ${user}=    Create Test User
    Login Via API    ${user}    alias=me

Cart Quantity Should Be
    [Arguments]    ${expected}
    ${resp}=    GET On Session    me    /api/cart    expected_status=200
    ${qty}=    Evaluate    sum(i['qty'] for i in $resp.json()['items'])
    Should Be Equal As Integers    ${qty}    ${expected}    msg=Cart holds ${qty} item(s), expected ${expected}

Ensure Cart Contains
    [Documentation]    Check before act: adding is not idempotent, so add only when the SKU is missing.
    ...    Safe to call twice; a retry can never add a second copy.
    [Arguments]    ${sku}
    ${resp}=    GET On Session    me    /api/cart    expected_status=200
    ${skus}=    Evaluate    [i['sku'] for i in $resp.json()['items']]
    IF    $sku not in $skus    Add To Cart Via API    ${sku}    1    alias=me

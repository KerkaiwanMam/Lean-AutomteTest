*** Settings ***
Documentation       Workbook 3.8 — STARTER. The tests and the data setup are written; the screen is not.
...                 1. Copy this file into YOUR framework from 3.3–3.6, as tests/L3_04_loanlab_history.robot.
...                 2. Fill in docs/templates/new-screen-intake.md for /loanlab/history BEFORE any locator.
...                 3. Create locators/history_locators.resource and pages/history_keywords.resource so these
...                    tests pass. Do not change the tests and do not touch core/ (target: 4 places in total).
...                 Run from tests/robot (the API resource is found through ${EXECDIR}). Until step 3 is done,
...                 Robot stops at "Resource file ... does not exist" — expected.
Resource            ../pages/history_keywords.resource
Resource            ${EXECDIR}${/}resources${/}api${/}loanlab_api.resource
Suite Setup         Open History Of A Loan With Two Payments And A Partial Reversal
Suite Teardown      Close All Browsers
Test Setup          Filter History    All    All


*** Test Cases ***
History Lists Every Transaction Newest First
    [Tags]    LL-RPT-01
    Loan Summary Should Be    ${LOAN}[loanNo]    ฿6,900.00
    History Column Should Be    txn-type    REVERSAL    PAYMENT    PAYMENT
    History Column Should Be    txn-status    POSTED    POSTED    PARTIALLY_REVERSED

Payment Row Shows Money And Settlement In The Screen Format
    [Tags]    LL-RPT-04
    History Row Should Show    ${PAYMENT_REF}
    ...    txn-amount=฿2,500.00    txn-balance-after=฿6,500.00    txn-settlement=Pending settlement

# Choice "1 test = 1 data set": same steps, only the data changes → one templated test, one row per
# combination. A failing row does not stop the others (templates continue on failure), and adding a
# combination is one line. Steps that differ (the two tests above) stay separate tests.
Filters Show Only Matching Rows
    [Tags]    LL-RPT-02
    [Template]    Filter Should Show Types
    PAYMENT     All                     PAYMENT    PAYMENT
    REVERSAL    All                     REVERSAL
    All         PARTIALLY_REVERSED      PAYMENT
    PAYMENT     POSTED                  PAYMENT

Filter Without Matches Says So
    [Tags]    LL-RPT-02
    Filter History    REVERSAL    REVERSED
    History Should Be Empty


*** Keywords ***
Open History Of A Loan With Two Payments And A Partial Reversal
    [Documentation]    Arrange through the API (fast, and independent of the payment screens), then open the
    ...    screen under test in the browser as the same customer.
    ${user}=    Create Test User
    ${token}=    Login Via API    ${user}
    ${loan}=    Create Loan For Customer    ${user}[username]    10000
    ${first}=    Pay Loan Via API    ${loan}[id]    1000
    ${second}=    Pay Loan Via API    ${loan}[id]    2500
    Login As Officer
    Reverse Payment Via API    ${first.json()}[transaction][id]    amount=400
    VAR    ${LOAN}    ${loan}    scope=SUITE
    VAR    ${PAYMENT_REF}    ${second.json()}[transaction][ref]    scope=SUITE
    Open App Browser
    Open Payment History    ${token}    ${loan}[id]

Filter Should Show Types
    [Arguments]    ${type}    ${status}    @{expected_types}
    Filter History    ${type}    ${status}
    History Column Should Be    txn-type    @{expected_types}

*** Settings ***
Documentation       Workbook 3.8 — a NEW screen (LoanLab Payment History) added to this framework without
...                 touching core/: 1 locators file + 1 page keywords file + this test file + the intake form
...                 (intake/payment-history.md). Run from tests/robot (ShopLab running, SHOPLAB_PASS set):
...                 robot --outputdir results/wb3-8 solutions/workbook/L3_layers/tests/L3_04_loanlab_history.robot
...                 The tests only READ, so they share one loan made once in Suite Setup through the API.
...                 A test that changed the data (a payment, a reversal) would build its own loan instead.
Resource            ../pages/history_keywords.resource
Resource            ../../../../resources/api/loanlab_api.resource
Suite Setup         Open History Of A Loan With Two Payments And A Partial Reversal
Suite Teardown      Close All Browsers
Test Setup          Filter History    All    All
Test Tags           workbook    level3    ui    selenium    loanlab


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

*** Settings ***
Documentation       Workbook 4.3 — prove the result in the database after acting through the API
...                 (DatabaseLibrary, SQLite). The connection is READ-ONLY: a test must never fix data by hand.
...                 Money is stored in satang (integer): 750.25 THB = 75025.
...                 Check Row Count replaces the deprecated Row Count Is 0 (DatabaseLibrary 2.x warns about it).
Library             DatabaseLibrary
Resource            ../../resources/api/loanlab_api.resource
Variables           ../../resources/variables.py
Suite Setup         Connect Read Only
Suite Teardown      Disconnect From Database
Test Tags           workbook    level4    db    loanlab


*** Test Cases ***
A Posted Payment Is One Ledger Row With The Right Amount
    ${loan}=    Customer With A Loan    10000
    Pay Loan Via API    ${loan}[id]    750.25
    ${rows}=    Query    SELECT type, status, amount_satang, balance_after_satang, txn_ref FROM ll_transactions WHERE loan_id = ${loan}[id]
    Length Should Be    ${rows}    1    msg=Expected exactly one transaction row for loan ${loan}[id], found ${rows}
    Should Be Equal    ${rows}[0][0]    PAYMENT
    Should Be Equal    ${rows}[0][1]    POSTED
    Should Be Equal As Integers    ${rows}[0][2]    75025
    Should Be Equal As Integers    ${rows}[0][3]    924975
    Should Match Regexp    ${rows}[0][4]    ^PM-\\d{8}-\\d{6}$

A Rejected Payment Leaves No Row Behind
    [Tags]    LL-PAY-10
    ${loan}=    Customer With A Loan    10000
    Pay Loan Via API    ${loan}[id]    499.99    expected_status=400
    Check Row Count    SELECT 1 FROM ll_transactions WHERE loan_id = ${loan}[id]    ==    0
    ${stored}=    Query    SELECT outstanding_satang FROM ll_loans WHERE id = ${loan}[id]
    Should Be Equal As Integers    ${stored}[0][0]    1000000

Ledger And Stored Balance Agree After Payment And Reversal
    [Documentation]    Same rule as the EOD reconciliation (LL-EOD-05): opening − net payments = outstanding.
    ${loan}=    Customer With A Loan    10000
    ${paid}=    Pay Loan Via API    ${loan}[id]    1000
    Login As Officer
    Reverse Payment Via API    ${paid.json()}[transaction][id]    amount=250
    Check Row Count
    ...    SELECT l.id FROM ll_loans l LEFT JOIN ll_transactions t ON t.loan_id = l.id AND t.type = 'PAYMENT' WHERE l.id = ${loan}[id] GROUP BY l.id HAVING l.opening_satang - COALESCE(SUM(t.amount_satang - t.reversed_satang), 0) <> l.outstanding_satang
    ...    ==    0

Every Reversal Points To An Existing Payment
    Check Row Count
    ...    SELECT t.id FROM ll_transactions t LEFT JOIN ll_transactions o ON o.id = t.original_txn_id WHERE t.type = 'REVERSAL' AND (o.id IS NULL OR o.type <> 'PAYMENT')
    ...    ==    0


*** Keywords ***
Connect Read Only
    [Documentation]    mode=ro makes SQLite refuse any write, so a mistaken UPDATE in a test fails loudly
    ...    instead of quietly changing the data it was supposed to check.
    Connect To Database    sqlite3    database=file:${DB_PATH}?mode=ro    uri=${True}    isolation_level=${None}

*** Settings ***
Documentation       Workbook 4.2 — API tests of LoanLab reversals and authorization with RequestsLibrary
...                 (REQUIREMENTS-LOANLAB.md §4 and §6). Each test builds its own customer and loan.
...                 Grader:  --bugs LL-BUG-06,LL-BUG-07,LL-BUG-08,LL-BUG-09,LL-BUG-13
Resource            ../../resources/api/loanlab_api.resource
Test Tags           workbook    level4    api    loanlab


*** Test Cases ***
A Customer Cannot Read Another Customer's Loan
    [Tags]    LL-SEC-02    security
    ${loan}=    Customer With A Loan    alias=owner
    ${other}=    Create Test User
    Login Via API    ${other}    alias=other
    ${resp}=    GET On Session    other    /api/loanlab/loans/${loan}[id]    expected_status=404
    Should Be Equal    ${resp.json()}[error][code]    NOT_FOUND
    ${resp}=    GET On Session    other    /api/loanlab/loans/${loan}[id]/transactions    expected_status=404

A Customer Cannot Post A Reversal
    [Tags]    LL-REV-01    security
    ${loan}=    Customer With A Loan
    ${paid}=    Pay Loan Via API    ${loan}[id]    1000
    ${resp}=    Reverse Payment Via API    ${paid.json()}[transaction][id]    alias=shoplab    expected_status=403
    Loan Balance Should Be    ${loan}[id]    9000

Partial Reversal Restores Part Of The Balance
    [Tags]    LL-REV-04    LL-REV-07
    ${loan}=    Customer With A Loan
    ${paid}=    Pay Loan Via API    ${loan}[id]    1000
    Login As Officer
    Reverse Payment Via API    ${paid.json()}[transaction][id]    amount=400
    Loan Balance Should Be    ${loan}[id]    9400
    ${txn}=    Get Transaction Via API    ${paid.json()}[transaction][id]
    Should Be Equal    ${txn}[status]    PARTIALLY_REVERSED
    Should Be Equal As Numbers    ${txn}[reversedAmount]    400

The Same Reversal Reference Is Refused The Second Time
    [Tags]    LL-REV-09
    ${loan}=    Customer With A Loan
    ${paid}=    Pay Loan Via API    ${loan}[id]    1000
    Login As Officer
    ${reference}=    Unique Reversal Reference
    Reverse Payment Via API    ${paid.json()}[transaction][id]    amount=100    reference=${reference}
    ${resp}=    Reverse Payment Via API    ${paid.json()}[transaction][id]    amount=100    reference=${reference}
    ...    expected_status=409
    Should Be Equal    ${resp.json()}[error][code]    DUPLICATE_REVERSAL
    Loan Balance Should Be    ${loan}[id]    9100

Payment Response Has Every Field The Contract Promises
    [Tags]    LL-PAY-09    contract
    ${loan}=    Customer With A Loan
    ${resp}=    Pay Loan Via API    ${loan}[id]    750.25
    ${txn}=    Set Variable    ${resp.json()}[transaction]
    FOR    ${field}    IN    id    ref    type    amount    status    businessDate    balanceAfter
        Dictionary Should Contain Key    ${txn}    ${field}    msg=Payment response has no "${field}" (LL-PAY-09)
    END
    # "ref" is the transaction number PM-YYYYMMDD-NNNNNN. "reference" is the officer's reversal-request
    # reference (LL-REV-03) and is null on a payment — read the response, do not guess field names.
    Should Match Regexp    ${txn}[ref]    ^PM-\\d{8}-\\d{6}$
    Should Be Equal    ${txn}[reference]    ${None}
    Should Be Equal    ${txn}[type]    PAYMENT
    Should Be Equal As Numbers    ${txn}[balanceAfter]    9249.75

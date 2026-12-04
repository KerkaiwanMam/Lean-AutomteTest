*** Settings ***
Documentation       Workbook 6.1 — a Python library as an independent oracle (handbook chapter 19).
...                 The oracle computes what the requirement says; the API must agree with it.
...                 Generate the library's documentation with Libdoc (Exercise 6.4):
...                 python -m robot.libdoc solutions/workbook/libraries/LoanLabRules.py results/libdoc/LoanLabRules.html
Library             libraries/LoanLabRules.py
Resource            ../../resources/api/loanlab_api.resource
Test Tags           workbook    level6    loanlab


*** Test Cases ***
Oracle Knows The Minimum Payment
    [Template]    Minimum Should Be
    10000       500.00
    500         500.00
    300         300.00
    0.01        0.01

Oracle Knows Business Days
    [Template]    Next Business Day Should Be
    2026-01-05    2026-01-06
    2026-01-09    2026-01-12
    2026-01-10    2026-01-12
    2026-01-11    2026-01-12

API Agrees With The Oracle On Every Boundary
    [Tags]    api
    [Template]    API Decision Should Match Oracle
    10000    499.99
    10000    500.00
    10000    10000.00
    10000    10000.01
    300      299.99
    300      300.00


*** Keywords ***
Minimum Should Be
    [Arguments]    ${outstanding}    ${expected}
    ${minimum}=    Expected Minimum Payment    ${outstanding}
    Should Be Equal As Numbers    ${minimum}    ${expected}

Next Business Day Should Be
    [Arguments]    ${day}    ${expected}
    ${next}=    Next Business Day    ${day}
    Should Be Equal    ${next}    ${expected}

API Decision Should Match Oracle
    [Arguments]    ${outstanding}    ${amount}
    ${expected}=    Expected Payment Decision    ${outstanding}    ${amount}
    ${loan}=    Customer With A Loan    ${outstanding}
    ${resp}=    Pay Loan Via API    ${loan}[id]    ${amount}    expected_status=anything
    IF    $expected in ("ACTIVE", "CLOSED")
        Should Be Equal As Integers    ${resp.status_code}    201
        Should Be Equal    ${resp.json()}[loan][status]    ${expected}
    ELSE
        Should Be Equal    ${resp.json()}[error][code]    ${expected}
        ...    msg=Paying ${amount} on ${outstanding}: API says ${resp.json()}[error][code], the requirement says ${expected}
    END

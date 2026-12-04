*** Settings ***
Documentation       Workbook 4.1 — data-driven decision table of LoanLab payments (LL-PAY-03..08, §3 of
...                 REQUIREMENTS-LOANLAB.md), data in data/payment_rules.csv (handbook chapter 10).
...                 - the CSV is validated in Suite Setup: a broken row stops the run with every problem listed;
...                 - a row that does not belong to this profile is SKIPPED with a reason, never a silent PASS;
...                 - choose rows from the command line:  --variable ROWS:R4   (tag pattern with spaces: "ROWS:R4 OR R5"; RF 7.5.1 warns that R4ORR5 will mean something else in RF 8)
...                   Plain --include R4 does NOT work: Robot filters tags BEFORE DataDriver creates the tests,
...                   so the placeholder test (no R4 tag) is removed first. DataDriver's include= option filters rows.
...                 - run the nightly rows too:  --variable SUITE_PROFILE:full
...                 Grader:  python tools/grade_suite.py --cwd tests/robot
...                          --cmd "robot --outputdir {out} solutions/workbook/L4_01_payment_rules_data_driven.robot"
...                          --bugs LL-BUG-01,LL-BUG-02,LL-BUG-03,LL-BUG-04,LL-BUG-05
Library             DataDriver    file=data/payment_rules.csv    dialect=excel    encoding=utf-8    include=${ROWS}
Library             libraries/WorkbookData.py
Resource            ../../resources/api/loanlab_api.resource
Suite Setup         Payment Rules File Should Be Valid    ${CURDIR}${/}data${/}payment_rules.csv
Test Template       Payment Should Be Decided
Test Tags           workbook    level4    api    loanlab    data-driven


*** Variables ***
# "all" rows run in every profile; "full" rows only in the nightly regression (big loans, slower).
${SUITE_PROFILE}    smoke
# Tag pattern of the rows to run; empty = every row.
${ROWS}             ${EMPTY}


*** Test Cases ***
Placeholder — one test per CSV row
    ${EMPTY}    ${EMPTY}    ${EMPTY}    ${EMPTY}    ${EMPTY}    ${EMPTY}    ${EMPTY}


*** Keywords ***
Payment Should Be Decided
    [Arguments]    ${account_status}    ${loan_state}    ${outstanding}    ${amount}
    ...    ${expected_status}    ${expected_result}    ${run_on}
    Skip If    '${run_on}' != 'all' and '${run_on}' != '${SUITE_PROFILE}'
    ...    Row belongs to profile "${run_on}", this run is "${SUITE_PROFILE}" (use --variable SUITE_PROFILE:${run_on})
    # Arrange — straight into the state the row needs, through the test hooks
    ${loan}=    Customer With A Loan    ${outstanding}    ${account_status}
    IF    '${loan_state}' == 'CLOSED'
        Pay Loan Via API    ${loan}[id]    ${outstanding}
        Loan Balance Should Be    ${loan}[id]    0    CLOSED
        VAR    ${outstanding}    0
    END
    # Act
    ${resp}=    Pay Loan Via API    ${loan}[id]    ${amount}    expected_status=${expected_status}
    # Assert
    IF    ${expected_status} == 201
        Should Be Equal    ${resp.json()}[transaction][status]    POSTED
        Loan Balance Should Be    ${loan}[id]    ${{ round(${outstanding} - ${amount}, 2) }}    ${expected_result}
    ELSE
        Should Be Equal    ${resp.json()}[error][code]    ${expected_result}
        ...    msg=Paying ${amount} on ${outstanding} (${account_status}/${loan_state}) returned ${resp.json()}[error][code], expected ${expected_result}
        # LL-PAY-10: a rejected payment changes nothing
        Loan Balance Should Be    ${loan}[id]    ${outstanding}
    END

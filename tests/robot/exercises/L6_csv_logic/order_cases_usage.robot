*** Settings ***
Documentation       Workbook Exercise 6.6 — how the suites use the legacy keywords today. No app needed.
...                 After your migration, changing the ONE Resource line below to your new resource file
...                 must keep this suite green. Run from tests/robot:
...                 robot --outputdir results/ex6-6 exercises/L6_csv_logic/order_cases_usage.robot
Resource            order_cases_keywords.resource


*** Variables ***
${ORDER_CASES_CSV}      ${CURDIR}${/}data${/}order_cases.csv


*** Test Cases ***
All Usable Rows Are Read
    ${cases}=    Read Order Cases From CSV    ${ORDER_CASES_CSV}
    Length Should Be    ${cases}    4
    Should Be Equal    ${cases}[1][username]    jane
    Should Be Equal    ${cases}[1][product]    27" 4K Monitor

Selection Keeps File Order
    ${cases}=    Read Order Cases From CSV    ${ORDER_CASES_CSV}
    ${picked}=    Select Order Cases    ${cases}    TC-04; TC-01;
    ${ids}=    Evaluate    [c["Test Case ID"] for c in $picked]
    Should Be Equal    ${ids}    ${{ ["TC-01", "TC-04"] }}

Unknown Test Case ID Is An Error
    ${cases}=    Read Order Cases From CSV    ${ORDER_CASES_CSV}
    # STARTS: and not a glob pattern — in a glob, [...] is a character class, so ['TC-9'] would never match
    Run Keyword And Expect Error    STARTS: Test Case ID(s) not in the file: ['TC-9']
    ...    Select Order Cases    ${cases}    TC-01;TC-9

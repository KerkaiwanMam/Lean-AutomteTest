*** Settings ***
Documentation    Workbook 8.4 (part 1) — STARTER. The suite setup stands in for "seed the reference data" — slow and
...    must happen once per run. With --testlevelsplit every process runs the suite setup again.
...    Count the lines in results/l8-state/setup_log.txt after a pabot run, then make it 1.
Library    ../libs/counter.py
Suite Setup    Append Line    ${SETUP_LOG}    seeded
Test Template    Use Reference Data


*** Variables ***
${SETUP_LOG}    ${EXECDIR}${/}results${/}l8-state${/}setup_log.txt


*** Test Cases ***
Reference Row 1    1
Reference Row 2    2
Reference Row 3    3
Reference Row 4    4


*** Keywords ***
Use Reference Data
    [Arguments]    ${row}
    Sleep    0.3s    reason=stands in for reading reference row ${row}

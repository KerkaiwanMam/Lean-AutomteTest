*** Settings ***
Documentation    Workbook 8.4 (part 1) — solution. PabotLib runs the setup in the first process that gets
...    here; the others wait for it, and if it fails they fail too. The teardown runs after the last one.
...    Under plain robot (no pabot) these keywords just run the keyword once, so the suite works both ways.
...    Pass a keyword WITHOUT arguments: PabotLib re-resolves the arguments it is given, and on Windows the
...    backslashes of a path argument disappear (measured: "Invalid argument: 'C:Users...'").
Library    pabot.PabotLib
Library    ../libs/counter.py
Suite Setup    Run Setup Only Once    Seed Reference Data
Suite Teardown    Run Teardown Only Once    Clean Reference Data
Test Template    Use Reference Data


*** Variables ***
${SETUP_LOG}    ${EXECDIR}${/}results${/}l8-state${/}setup_log.txt
${TEARDOWN_LOG}    ${EXECDIR}${/}results${/}l8-state${/}teardown_log.txt


*** Test Cases ***
Reference Row 1    1
Reference Row 2    2
Reference Row 3    3
Reference Row 4    4


*** Keywords ***
Use Reference Data
    [Arguments]    ${row}
    Sleep    0.3s    reason=stands in for reading reference row ${row}

Seed Reference Data
    Append Line    ${SETUP_LOG}    seeded

Clean Reference Data
    Append Line    ${TEARDOWN_LOG}    cleaned

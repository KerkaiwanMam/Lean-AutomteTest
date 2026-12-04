*** Settings ***
Documentation    Workbook 8.3 (extension) — one resource per pabot executor, no locking needed.
...    ${PABOTEXECUTIONPOOLID} is the executor number (0, 1, 2 ...). Two tests running at the same moment
...    never share a number, so each gets its own debugging port / browser profile folder.
Library    ../libs/counter.py
Test Template    Use My Own Port


*** Variables ***
${PABOTEXECUTIONPOOLID}    0    # default for a plain robot run; pabot overrides it
${USAGE_LOG}    ${EXECDIR}${/}results${/}l8-state${/}ports_log.csv


*** Test Cases ***
Case 1    1
Case 2    2
Case 3    3
Case 4    4
Case 5    5
Case 6    6


*** Keywords ***
Use My Own Port
    [Arguments]    ${case}
    ${port}=    Evaluate    9222 + int($PABOTEXECUTIONPOOLID)
    Simulate Order With Account    ${USAGE_LOG}    port-${port}

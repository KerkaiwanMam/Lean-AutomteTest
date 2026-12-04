*** Settings ***
Documentation    Workbook 8.3 — STARTER. Every test logs in as the same practice account. Fine with robot,
...    unsafe with pabot: two tests can use one account at the same moment (think: one empties the cart while
...    the other checks out). Prove the overlap from the log, then give each running test its own account.
Library    ../libs/counter.py


*** Variables ***
${ACCOUNT}    tester_01
${USAGE_LOG}    ${EXECDIR}${/}results${/}l8-state${/}accounts_log.csv


*** Test Cases ***
Order A1 Is Placed
    Simulate Order With Account    ${USAGE_LOG}    ${ACCOUNT}

Order A2 Is Placed
    Simulate Order With Account    ${USAGE_LOG}    ${ACCOUNT}

Order A3 Is Placed
    Simulate Order With Account    ${USAGE_LOG}    ${ACCOUNT}

*** Settings ***
Documentation    Workbook 8.3 — solution. The account comes from the value set file, not from the suite.
...    Run with: pabot --pabotlib --resourcefile solutions/workbook/L8_parallel/valueset.dat ...
Resource    ../resources/parallel.resource


*** Variables ***
${USAGE_LOG}    ${EXECDIR}${/}results${/}l8-state${/}accounts_log.csv


*** Test Cases ***
Order A1 Is Placed
    Place Order With A Free Account    ${USAGE_LOG}

Order A2 Is Placed
    Place Order With A Free Account    ${USAGE_LOG}

Order A3 Is Placed
    Place Order With A Free Account    ${USAGE_LOG}

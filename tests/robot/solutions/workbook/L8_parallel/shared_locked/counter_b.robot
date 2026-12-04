*** Settings ***
Documentation    Workbook 8.2 — solution. Same tests as the starter; only the keyword changed.
Resource    ../resources/parallel.resource


*** Variables ***
${COUNTER}    ${EXECDIR}${/}results${/}l8-state${/}counter.txt


*** Test Cases ***
Suite B Bump 1
    Bump Counter Safely    ${COUNTER}

Suite B Bump 2
    Bump Counter Safely    ${COUNTER}

Suite B Bump 3
    Bump Counter Safely    ${COUNTER}

Suite B Bump 4
    Bump Counter Safely    ${COUNTER}

Suite B Bump 5
    Bump Counter Safely    ${COUNTER}

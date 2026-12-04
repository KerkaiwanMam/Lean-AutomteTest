*** Settings ***
Documentation    Workbook 8.2 — STARTER. Three suites x 5 tests each add 1 to the same file, so it must end at 15.
...    Run once with robot and once with pabot (see the workbook), then read the file. Fix it without
...    changing what each test does and without making the suites run one after another.
Library    ../libs/counter.py


*** Variables ***
${COUNTER}    ${EXECDIR}${/}results${/}l8-state${/}counter.txt


*** Test Cases ***
Suite C Bump 1
    Bump Counter    ${COUNTER}

Suite C Bump 2
    Bump Counter    ${COUNTER}

Suite C Bump 3
    Bump Counter    ${COUNTER}

Suite C Bump 4
    Bump Counter    ${COUNTER}

Suite C Bump 5
    Bump Counter    ${COUNTER}

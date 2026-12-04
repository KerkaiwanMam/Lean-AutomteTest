*** Settings ***
Documentation       Workbook 1.2 — the 4 variable signs, scopes and priorities (handbook chapter 4).
...                 Run three times and compare the "Command Line Wins" test:
...                 robot --outputdir results/wb solutions/workbook/L1_02_variables.robot                       (pass)
...                 robot --outputdir results/wb --variable SHIPPING_FEE:99 solutions/...                       (fail: 99 != 50)
...                 robot --outputdir results/wb --variable SHIPPING_FEE:99 --variable EXPECTED_FEE:99 ...    (pass)
Test Tags           workbook    level1    offline


*** Variables ***
${SHIPPING_FEE}         50
${EXPECTED_FEE}         50
@{CATEGORIES}           books    electronics    fashion    home    sports
&{CUSTOMER_ROW}         username=customer    role=customer    active=${True}
${ENV_NAME}             %{WORKBOOK_ENV=local}


*** Test Cases ***
Scalar List And Dict Are Different Views
    Should Be Equal    ${CATEGORIES}[0]    books
    Length Should Be    ${CATEGORIES}    5
    Should Be Equal    ${CUSTOMER_ROW}[username]    customer
    Should Be True    ${CUSTOMER_ROW}[active]
    # @{...} spreads a list into separate arguments; ${...} passes the whole list as one value
    Should Contain    ${CATEGORIES}    home

Python Expressions Need No Keyword
    VAR    ${total}    ${{ ${SHIPPING_FEE} * 2 + 7 }}
    Should Be Equal As Integers    ${total}    107
    # $var (no braces) inside ${{ }} passes the real Python object, not its text
    Should Be True    $CATEGORIES == sorted($CATEGORIES)

Environment Variable With A Default
    # %{NAME=default} reads the OS environment and falls back to the default
    Should Not Be Empty    ${ENV_NAME}
    Log    Running against environment: ${ENV_NAME}

Command Line Wins Over The Variables Section
    Should Be Equal As Integers    ${SHIPPING_FEE}    ${EXPECTED_FEE}

Suite Scope Survives To The Next Test
    VAR    ${RUN_ID}    WB-${{ __import__('random').randint(1000, 9999) }}    scope=SUITE
    Should Match Regexp    ${RUN_ID}    ^WB-\\d{4}$

Next Test Sees The Suite Variable
    Variable Should Exist    ${RUN_ID}
    Should Start With    ${RUN_ID}    WB-

Local Scope Does Not Leak
    Local Only
    Variable Should Not Exist    ${local_value}


*** Keywords ***
Local Only
    VAR    ${local_value}    inside the keyword
    Should Be Equal    ${local_value}    inside the keyword

*** Settings ***
Documentation       Workbook 3.7 — SOLUTION run: the starter tests with the fixed locators. The test cases are
...                 a copy of exercises/L3_xpath/xpath_tests.robot — keep the two in sync. Run from tests/robot:
...                 robot --outputdir results/ex3-7s solutions/workbook/L3_xpath/xpath_tests_fixed.robot
...                 Each test checks the match count first, then uses an oracle that reads the page itself, so
...                 a locator that clicks the wrong element cannot pass by luck.
Library             SeleniumLibrary    implicit_wait=0s
Variables           ../../../resources/variables.py
Resource            ${LOCATORS}
Resource            ../../../exercises/L3_xpath/xpath_page.resource
Suite Setup         Open Locator Lab
Suite Teardown      Close All Browsers
Test Setup          Reset Locator Lab
Test Tags           workbook    level3    ui    selenium    xpath


*** Variables ***
${LOCATORS}         ${CURDIR}${/}xpath_locators.resource


*** Test Cases ***
Amount Goes Into The Amount Field
    Locator Should Match Once    ${AMOUNT_INPUT}    Amount input
    Input Text    ${AMOUNT_INPUT}    500
    Label Of Form Item Should Be    ${AMOUNT_INPUT}    Amount

Account No Is Still Found After A New Build
    Click Button    ${RERENDER_BUTTON}
    Locator Should Match Once    ${ACCOUNT_NO_INPUT}    Account no. input
    Input Text    ${ACCOUNT_NO_INPUT}    100-200-10
    Label Of Form Item Should Be    ${ACCOUNT_NO_INPUT}    Account no.

Tab Is Found By Its Whole Visible Text
    ${payments}=    From Template    ${TAB_BY_NAME}    name=Payments
    ${loan}=    From Template    ${TAB_BY_NAME}    name=Loan details
    Click Element    ${payments}
    Locator Should Match Once    ${loan}    Tab "Loan details"
    Click Element    ${loan}
    Element Text Should Be    ${TAB_PANEL}    Panel: Loan details

Submenu Opens Without Collapsing Its Parent
    ${customers}=    From Template    ${MENU_TITLE_BY_NAME}    name=Customers
    ${search}=    From Template    ${MENU_TITLE_BY_NAME}    name=Customer search
    ${by_name}=    From Template    ${MENU_LEAF_BY_NAME}    name=By name
    Click Element    ${customers}
    Locator Should Match Once    ${search}    Menu title "Customer search"
    Click Element    ${search}
    Click Element    ${by_name}
    Element Text Should Be    ${RESULT}    Opened: By name

Details Button Of Exactly One Account
    ${details}=    From Template    ${DETAILS_BUTTON_BY_ACCOUNT}    account=100-200-1
    Locator Should Match Once    ${details}    Details button of account 100-200-1
    Click Element    ${details}
    Element Text Should Be    ${RESULT}    Details: 100-200-1 (Ann Lee)

Status Is Read By Column Header
    ${cell}=    From Template    ${STATUS_CELL_BY_ACCOUNT}    account=100-200-10
    Locator Should Match Once    ${cell}    Status cell of account 100-200-10
    Element Text Should Be    ${cell}    Active

Read-only Value Is Found From Its Label
    ${branch}=    From Template    ${READONLY_VALUE_BY_LABEL}    label=Branch
    ${note}=    From Template    ${READONLY_VALUE_BY_LABEL}    label=Note
    Locator Should Match Once    ${branch}    Value next to "Branch"
    Element Text Should Be    ${branch}    Head office
    Element Text Should Be    ${note}    Amount due is recalculated every night

Dialog Field Is Not The Page Field
    Locator Should Match Once    ${CUSTOMER_NO_INPUT}    Customer no. on the page (dialog closed)
    Click Button    ${OPEN_DIALOG_BUTTON}
    Locator Should Match Once    ${DIALOG_CUSTOMER_NO_INPUT}    Customer no. in the dialog
    Locator Should Match Once    ${CUSTOMER_NO_INPUT}    Customer no. on the page (dialog open)
    Input Text    ${DIALOG_CUSTOMER_NO_INPUT}    C001
    Element Should Be Inside Dialog    ${DIALOG_CUSTOMER_NO_INPUT}
    Textfield Value Should Be    ${CUSTOMER_NO_INPUT}    ${EMPTY}
    Click Button    ${CLOSE_DIALOG_BUTTON}

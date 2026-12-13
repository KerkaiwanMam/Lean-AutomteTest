*** Settings ***
Documentation       Workbook 5.6 — STARTER: five traps from real projects, rebuilt on Elements Lab card 17
...                 (/lab#field-traps). The keywords look reasonable; each one hides a trap. Do not change the
...                 tests — fix the keywords. Run from tests/robot (ShopLab running):
...                 robot --outputdir results/ex5-6 exercises/L5_field_traps.robot
...                 The traps are layered: fixing one can make a test fail further on, at the next trap.
Library             SeleniumLibrary    implicit_wait=0s
Library             Collections
Variables           ../resources/variables.py
Suite Setup         Open Field Traps
Suite Teardown      Close All Browsers
Test Setup          Reload Page


*** Variables ***
${SEARCH_TIMEOUT}       5s
${CUSTOMER_INPUT}       id:ft-customer
${ORDER_INPUT}          id:ft-order
${SEARCH_BUTTON}        id:ft-search
${EXPIRE_CHECKBOX}      id:ft-expire
${MASK}                 id:ft-mask
${RESULT_ROWS}          css:#ft-table tbody tr
${DIALOG}               id:ft-dialog
${DIALOG_CODE}          id:ft-dialog-code
${DIALOG_OK}            id:ft-dialog-ok
${GROUP_TITLE}          xpath://div[@id='ft-sidebar']//button[contains(@class,'ft-group-title')][normalize-space(.)='{group}']
${GROUP_ITEM}           xpath://div[@id='ft-sidebar']//div[contains(@class,'ft-group')][button[normalize-space(.)='{group}']]//button[normalize-space(.)='{item}']
${OPENED}               id:ft-opened
${EVIDENCE_DIR}         ${OUTPUT DIR}${/}evidence


*** Test Cases ***
1 Each Search Uses Only Its Own Criteria
    Search Orders    customer=C003
    Result Count Should Be    3
    Search Orders    order=O-1001
    Result Count Should Be    1

2 Results Are Read After Loading Has Finished
    Search Orders    customer=C001
    Result Count Should Be    2

3 Expired Session Must Stop The Run
    Search And Record    C009
    Select Checkbox    ${EXPIRE_CHECKBOX}
    Run Keyword And Expect Error    STARTS:Unexpected error E-SESSION    Search And Record    C001

4 Next Search Works After A No-data Dialog
    Search And Record    C009
    Search Orders    customer=C001
    Result Count Should Be    2

5 Item In A Long Sidebar Group Opens
    Open Back-office Item    Reports    Monthly
    Element Text Should Be    ${OPENED}    Reports / Monthly


*** Keywords ***
Open Field Traps
    VAR    ${options}    add_argument("--window-size=1280,900")
    IF    ${HEADLESS}    VAR    ${options}    ${options};add_argument("--headless=new")
    Open Browser    ${BASE_URL}/lab#field-traps    chrome    options=${options}

Search Orders
    [Documentation]    Types only the criteria given, clicks Search and waits for the loading mask to go.
    [Arguments]    &{criteria}
    IF    'customer' in $criteria    Input Text    ${CUSTOMER_INPUT}    ${criteria}[customer]
    IF    'order' in $criteria    Input Text    ${ORDER_INPUT}    ${criteria}[order]
    Click Button    ${SEARCH_BUTTON}
    Wait Until Element Is Not Visible    ${MASK}    timeout=${SEARCH_TIMEOUT}

Result Count Should Be
    [Arguments]    ${expected}
    ${count}=    Get Element Count    ${RESULT_ROWS}
    Should Be Equal As Integers    ${count}    ${expected}    Expected ${expected} result row(s), found ${count}

Search And Record
    [Documentation]    Searches one customer. An error dialog means the customer has no orders: record it with
    ...    a screenshot and go on with the next customer.
    [Arguments]    ${customer}
    Search Orders    customer=${customer}
    ${dialog}=    Run Keyword And Return Status    Wait Until Element Is Visible    ${DIALOG}    timeout=2s
    IF    ${dialog}
        Run Keyword And Ignore Error    Click Button    xpath://div[@id='ft-dialog']//button[text()='Ok']
        Capture Page Screenshot    ${EVIDENCE_DIR}${/}no-data-${customer}.png
        Log    ${customer}: no data
    END

Is Group Expanded
    [Documentation]    True when the first item of the group can be seen inside the sidebar.
    [Arguments]    ${group}
    ${title}=    Get WebElement    ${{ $GROUP_TITLE.replace('{group}', $group) }}
    ${seen}=    Execute Javascript
    ...    const list = arguments[0].nextElementSibling, box = document.getElementById('ft-sidebar');
    ...    if (list.classList.contains('hidden')) { return false; }
    ...    const r = list.firstElementChild.getBoundingClientRect(), b = box.getBoundingClientRect();
    ...    return r.top >= b.top && r.bottom <= b.bottom;
    ...    ARGUMENTS    ${title}
    RETURN    ${seen}

Open Back-office Item
    [Arguments]    ${group}    ${item}
    VAR    ${expanded}    ${False}
    FOR    ${attempt}    IN RANGE    3
        Click Element    ${{ $GROUP_TITLE.replace('{group}', $group) }}
        ${expanded}=    Is Group Expanded    ${group}
        IF    ${expanded}    BREAK
    END
    IF    not ${expanded}    Fail    Group "${group}" did not expand after 3 clicks
    Click Element    ${{ $GROUP_ITEM.replace('{group}', $group).replace('{item}', $item) }}

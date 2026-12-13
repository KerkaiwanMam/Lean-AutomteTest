*** Settings ***
Documentation       Workbook 5.6 — solution. Same tests as the starter; only the keywords changed. Each fixed keyword
...                 says in [Documentation] which trap it closes. Run from tests/robot (ShopLab running):
...                 robot --outputdir results/ex5-6s solutions/workbook/L5_06_field_traps_fixed.robot
Library             SeleniumLibrary    implicit_wait=0s
Library             Collections
Variables           ../../resources/variables.py
Suite Setup         Open Field Traps
Suite Teardown      Close All Browsers
Test Setup          Reload Page
Test Tags           workbook    level5    ui    selenium    field-traps


*** Variables ***
${SEARCH_TIMEOUT}       5s
# The mask shows up about 80 ms after the click; 1 s is plenty, and a fast answer may never show it at all
${MASK_APPEAR_TIMEOUT}  1s
# After OK the dialog box disappears at once; its backdrop fades out for 0.6 s
${DIALOG_CLOSE_TIMEOUT}    2s
# Allowlist: the ONLY error codes that mean "this customer has no orders". Anything else stops the run.
@{NO_DATA_CODES}        E-NODATA
${CUSTOMER_INPUT}       id:ft-customer
${ORDER_INPUT}          id:ft-order
${SEARCH_BUTTON}        id:ft-search
${EXPIRE_CHECKBOX}      id:ft-expire
${MASK}                 id:ft-mask
${RESULT_ROWS}          css:#ft-table tbody tr
${DIALOG}               id:ft-dialog
${DIALOG_CODE}          id:ft-dialog-code
${DIALOG_BOX}           css:#ft-dialog .modal
${DIALOG_OK}            id:ft-dialog-ok
${GROUP_TITLE}          xpath://div[@id='ft-sidebar']//button[contains(@class,'ft-group-title')][normalize-space(.)='{group}']
${GROUP_LIST}           xpath://div[@id='ft-sidebar']//div[contains(@class,'ft-group')][button[normalize-space(.)='{group}']]/ul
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
    [Documentation]    Trap 1 — the form keeps its values between searches. Type EVERY field on each search:
    ...    Input Text clears the field first, so an empty value means "clear this criterion".
    [Arguments]    ${customer}=${EMPTY}    ${order}=${EMPTY}
    Input Text    ${CUSTOMER_INPUT}    ${customer}
    Input Text    ${ORDER_INPUT}    ${order}
    Click Button    ${SEARCH_BUTTON}
    Wait Until Search Has Finished

Wait Until Search Has Finished
    [Documentation]    Trap 2 — the mask appears a moment AFTER the click. "Mask not visible" checked at once is
    ...    already true before loading has even started. Wait for loading to START (briefly; a fast answer
    ...    may skip the mask), then for it to END.
    Run Keyword And Ignore Error    Wait Until Element Is Visible    ${MASK}    timeout=${MASK_APPEAR_TIMEOUT}
    Wait Until Element Is Not Visible    ${MASK}    timeout=${SEARCH_TIMEOUT}

Result Count Should Be
    [Arguments]    ${expected}
    ${count}=    Get Element Count    ${RESULT_ROWS}
    Should Be Equal As Integers    ${count}    ${expected}    Expected ${expected} result row(s), found ${count}

Search And Record
    [Documentation]    Trap 3 — not every error means "no data". Only codes in ${NO_DATA_CODES} are accepted;
    ...    any other code (session expired, server error) fails at once, or every customer after it would be
    ...    recorded as "no data" and the run would still PASS.
    ...    Trap 4 — close the dialog with a locator that really matches (the button says "OK"; the starter
    ...    looked for "Ok" and hid the miss with Run Keyword And Ignore Error, so the open dialog blocked the
    ...    NEXT search: a domino failure far from the cause). Screenshot BEFORE closing: after OK the box is
    ...    gone and the picture proves nothing. Close the dialog even when failing.
    [Arguments]    ${customer}
    Search Orders    customer=${customer}
    ${dialog}=    Run Keyword And Return Status    Element Should Be Visible    ${DIALOG}
    IF    not ${dialog}    RETURN
    ${code}=    Get Text    ${DIALOG_CODE}
    Capture Element Screenshot    ${DIALOG_BOX}    ${EVIDENCE_DIR}${/}dialog-${customer}-${code}.png
    Close Error Dialog
    IF    $code not in $NO_DATA_CODES
        Fail    Unexpected error ${code} while searching customer ${customer}. Only ${NO_DATA_CODES} mean "no data";
        ...    this one means the system is not working — stop and check the session/server before re-running.
    END
    Log    ${customer}: no orders (${code})

Close Error Dialog
    [Documentation]    Waits for the whole dialog, backdrop included, to be gone before the next step. In our
    ...    measurement (Chrome 158) WebDriver could already click through the FADING backdrop, so this wait is
    ...    cheap insurance (at most 0.6 s), not the fix itself — the fix is that the dialog really gets closed.
    Click Button    ${DIALOG_OK}
    Wait Until Element Is Not Visible    ${DIALOG}    timeout=${DIALOG_CLOSE_TIMEOUT}

Is Group Expanded
    [Documentation]    Trap 5 — the check must use the same rule as the action after it. Click Element scrolls
    ...    an item into view itself, so "the list is displayed" is enough; requiring the item to be inside the
    ...    sidebar's visible area made the check stricter than the click and caused clicks that COLLAPSE the group.
    [Arguments]    ${group}
    ${expanded}=    Run Keyword And Return Status
    ...    Element Should Be Visible    ${{ $GROUP_LIST.replace('{group}', $group) }}
    RETURN    ${expanded}

Open Back-office Item
    [Documentation]    Clicking a group title toggles it, so clicking again is not a safe retry. Check first,
    ...    click only when the group is closed, then wait for the item itself.
    [Arguments]    ${group}    ${item}
    ${expanded}=    Is Group Expanded    ${group}
    IF    not ${expanded}    Click Element    ${{ $GROUP_TITLE.replace('{group}', $group) }}
    VAR    ${item_locator}    ${{ $GROUP_ITEM.replace('{group}', $group).replace('{item}', $item) }}
    Wait Until Element Is Visible    ${item_locator}    timeout=2s
    Click Element    ${item_locator}

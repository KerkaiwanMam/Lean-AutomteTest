*** Settings ***
Documentation       Workbook 3.7 — page keywords for Elements Lab card 16 (/lab#locators). Shared by the
...                 starter and the solution: do not edit. The "oracle" keywords check WHICH element a locator
...                 found by reading the page with JavaScript, independently of the locator under test —
...                 a test that only clicks can pass while it clicks the wrong element.
Library             SeleniumLibrary    implicit_wait=0s
Library             String


*** Keywords ***
Open Locator Lab
    VAR    ${options}    add_argument("--window-size=1280,900")
    IF    ${HEADLESS}    VAR    ${options}    ${options};add_argument("--headless=new")
    Open Browser    ${BASE_URL}/lab#locators    chrome    options=${options}
    Wait Until Element Is Visible    css:#ll-root .ll-item

Reset Locator Lab
    [Documentation]    Fresh page for every test: menus collapsed, dialog closed, new generated ids.
    Reload Page
    Wait Until Element Is Visible    css:#ll-root .ll-item

From Template
    [Documentation]    Fills {placeholders} of a locator template: From Template  ${TAB_BY_NAME}  name=Payments
    [Arguments]    ${template}    &{values}
    VAR    ${locator}    ${template}
    FOR    ${key}    ${value}    IN    &{values}
        ${locator}=    Replace String    ${locator}    {${key}}    ${value}
    END
    RETURN    ${locator}

Locator Should Match Once
    [Arguments]    ${locator}    ${what}
    ${count}=    Get Element Count    ${locator}
    IF    ${count} != 1
        Fail    ${what}: expected exactly 1 match, found ${count} for ${locator} — 0 = the locator is wrong
        ...    or the page is in another state; 2 or more = Selenium silently uses the first one, so add
        ...    the condition that tells the wanted element apart from the others.
    END

Label Of Form Item Should Be
    [Documentation]    Oracle: the label of the form item that holds the element the locator found.
    [Arguments]    ${locator}    ${expected}
    ${element}=    Get WebElement    ${locator}
    ${label}=    Execute Javascript
    ...    return arguments[0].closest('.ll-item').querySelector('.ll-label').textContent.trim();
    ...    ARGUMENTS    ${element}
    Should Be Equal    ${label}    ${expected}
    ...    The locator found the input of "${label}", not of "${expected}"    values=False

Element Should Be Inside Dialog
    [Documentation]    Oracle: the element the locator found is inside the open dialog, not on the page.
    [Arguments]    ${locator}
    ${element}=    Get WebElement    ${locator}
    ${inside}=    Execute Javascript    return arguments[0].closest('[role="dialog"]') !== null;
    ...    ARGUMENTS    ${element}
    Should Be True    ${inside}    The locator found an element on the page, not in the dialog

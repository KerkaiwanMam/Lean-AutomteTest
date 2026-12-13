*** Settings ***
Documentation       Workbook 3.5 — solution, SeleniumLibrary half. The two things the starter tries to check,
...                 each written ONE correct way. Rule: wait for the signal that proves the result,
...                 with a named timeout, then assert. Never wait for "the button I just clicked".
Library             SeleniumLibrary    timeout=${DEFAULT_TIMEOUT}    implicit_wait=0s
Variables           ../../../resources/variables.py
Test Setup          Open Lab In Chrome
Test Teardown       Close All Browsers
Test Tags           workbook    level3    ui    selenium    waits


*** Variables ***
${DEFAULT_TIMEOUT}      10s
# The loading API takes 2.5 s and the delayed button enables after 3 s: 8 s = worst case plus margin.
# A passing run still finishes as soon as the signal appears; this is a ceiling, not a delay.
${LAB_TIMEOUT}          8s
${LOADED}               Hello World! Content loaded.


*** Test Cases ***
Dynamic Loading Shows The Loaded Text
    [Documentation]    Fixes starter A, B and D. #loaded-text is in the DOM from the start, so "is in the DOM"
    ...    (implicit wait, Page Should Contain Element) proves nothing; "is visible" is the real signal.
    Click Element    id:start-loading
    Wait Until Element Is Visible    id:loaded-text    timeout=${LAB_TIMEOUT}
    Element Text Should Be    id:loaded-text    ${LOADED}

Delayed Button Can Be Clicked Once Enabled
    [Documentation]    Fixes starter E. Selenium clicks a disabled button WITHOUT an error and nothing happens:
    ...    the failure shows up one step later, as a wrong text. Wait for "enabled" before the click.
    Wait Until Element Is Enabled    id:delayed-enable    timeout=${LAB_TIMEOUT}
    Click Element    id:delayed-enable
    Element Text Should Be    id:delayed-enable    Clicked!


*** Keywords ***
Open Lab In Chrome
    VAR    ${options}    add_argument("--window-size=1280,900")
    IF    ${HEADLESS}    VAR    ${options}    ${options};add_argument("--headless=new")
    Open Browser    ${BASE_URL}/lab    chrome    options=${options}

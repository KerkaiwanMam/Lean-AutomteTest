*** Settings ***
Documentation       Workbook Exercise 3.5 — STARTER (SeleniumLibrary half). An experiment, not a suite to keep:
...                 six ways to wait for the same two things on the Elements Lab (/lab section 2).
...                 BEFORE running, write down which cases you expect to PASS and which to FAIL, and why.
...                 Then run it 3 times and compare. Run from tests/robot:
...                 robot --outputdir results/ex3-5 exercises/L3_waits/sel_waits.robot
...
...                 What the page does: "Start" calls an API that takes 2.5 s, then shows
...                 "Hello World! Content loaded." in #loaded-text (the <p> is in the DOM from the start,
...                 hidden and empty). The "Wait for me" button is disabled for the first 3 s after page load.
Library             SeleniumLibrary    implicit_wait=0s
Variables           ../../resources/variables.py
Test Setup          Open Lab In Chrome
Test Teardown       Close All Browsers


*** Variables ***
${LOADED}       Hello World! Content loaded.


*** Test Cases ***
A No Wait At All
    Click Element    id:start-loading
    Element Text Should Be    id:loaded-text    ${LOADED}

B Wait Until The Button Is Enabled, Then Check
    Wait Until Element Is Enabled    id:start-loading
    Click Element    id:start-loading
    Element Text Should Be    id:loaded-text    ${LOADED}

C Wait For The Result Itself
    Click Element    id:start-loading
    Wait Until Element Is Visible    id:loaded-text    timeout=8s
    Element Text Should Be    id:loaded-text    ${LOADED}

D Implicit Wait Only
    Set Selenium Implicit Wait    5s
    Click Element    id:start-loading
    Element Text Should Be    id:loaded-text    ${LOADED}

E Click A Button That Is Still Disabled
    Click Element    id:delayed-enable
    Element Text Should Be    id:delayed-enable    Clicked!

F Wait Until Enabled, Then Click
    Wait Until Element Is Enabled    id:delayed-enable    timeout=8s
    Click Element    id:delayed-enable
    Element Text Should Be    id:delayed-enable    Clicked!


*** Keywords ***
Open Lab In Chrome
    VAR    ${options}    add_argument("--window-size=1280,900")
    IF    ${HEADLESS}    VAR    ${options}    ${options};add_argument("--headless=new")
    Open Browser    ${BASE_URL}/lab    chrome    options=${options}

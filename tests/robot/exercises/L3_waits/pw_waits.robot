*** Settings ***
Documentation       Workbook Exercise 3.5 — STARTER (Browser library half). The same page and the same two
...                 things as sel_waits.robot, written with the Browser library (Playwright).
...                 Predict first, then run 3 times. Run from tests/robot:
...                 robot --outputdir results/ex3-5pw exercises/L3_waits/pw_waits.robot
...
...                 The library is imported here WITH ITS DEFAULTS on purpose: the defaults are what this
...                 experiment is about. Real suites import it once, from resources/browser.resource.
Library             Browser
Variables           ../../resources/variables.py
Test Setup          Open Lab In Chromium
Test Teardown       Close Browser    ALL


*** Variables ***
${LOADED}       Hello World! Content loaded.


*** Test Cases ***
A Assertion Operator, No Explicit Wait
    Click    id=start-loading
    Get Text    id=loaded-text    ==    ${LOADED}

B Read The Value, Then Compare It
    Click    id=start-loading
    ${text}=    Get Text    id=loaded-text
    Should Be Equal    ${text}    ${LOADED}

C Wait For The State, Then Assert
    Click    id=start-loading
    Wait For Elements State    id=loaded-text    visible    timeout=8s
    Get Text    id=loaded-text    ==    ${LOADED}

D Longer Assertion Retry
    Set Retry Assertions For    5s
    Click    id=start-loading
    Get Text    id=loaded-text    ==    ${LOADED}

E Click A Button That Is Still Disabled
    Click    id=delayed-enable
    Get Text    id=delayed-enable    ==    Clicked!

F Very Short Timeout
    Set Browser Timeout    1s
    Click    id=delayed-enable
    Get Text    id=delayed-enable    ==    Clicked!


*** Keywords ***
Open Lab In Chromium
    # BROWSER_CHANNEL=chrome uses the installed Chrome when "rfbrowser init" skipped the bundled browsers
    New Browser    chromium    headless=${HEADLESS}    channel=${BROWSER_CHANNEL}
    New Page    ${BASE_URL}/lab

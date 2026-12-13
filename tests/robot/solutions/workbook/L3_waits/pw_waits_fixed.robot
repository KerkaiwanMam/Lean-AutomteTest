*** Settings ***
Documentation       Workbook 3.5 — solution, Browser library half. Same two checks as sel_waits_fixed.robot.
...                 What Playwright waits for by itself: an ACTION (Click, Fill Text) waits until the element
...                 is visible, stable, enabled and receives events — up to the library timeout.
...                 What it does NOT wait for long: an ASSERTION (Get Text ==) retries only for
...                 retry_assertions_for, 1 s by default, counted from the first failed attempt.
...                 So: delete the "wait until enabled" before a click, keep the wait for a slow result.
Library             Browser    timeout=${DEFAULT_TIMEOUT}
Variables           ../../../resources/variables.py
Test Setup          Open Lab In Chromium
Test Teardown       Close Browser    ALL
Test Tags           workbook    level3    ui    browser    waits


*** Variables ***
${DEFAULT_TIMEOUT}      10s
# Same reasoning as the Selenium half: 2.5 s API call, 3 s delayed enable, plus margin.
${LAB_TIMEOUT}          8s
${LOADED}               Hello World! Content loaded.


*** Test Cases ***
Dynamic Loading Shows The Loaded Text
    [Documentation]    Fixes starter A and B. The result takes 2.5 s, longer than the 1 s assertion retry,
    ...    so wait for the state explicitly. Raising retry_assertions_for for the whole suite (starter D)
    ...    also passes, but makes EVERY wrong assertion slow to fail.
    Click    id=start-loading
    Wait For Elements State    id=loaded-text    visible    timeout=${LAB_TIMEOUT}
    Get Text    id=loaded-text    ==    ${LOADED}

Delayed Button Can Be Clicked Once Enabled
    [Documentation]    Starter E already passes: Click waits for "enabled" (Playwright actionability).
    ...    No explicit wait needed — but the library timeout must be longer than the 3 s delay (starter F).
    Click    id=delayed-enable
    Get Text    id=delayed-enable    ==    Clicked!


*** Keywords ***
Open Lab In Chromium
    # BROWSER_CHANNEL=chrome uses the installed Chrome when "rfbrowser init" skipped the bundled browsers
    New Browser    chromium    headless=${HEADLESS}    channel=${BROWSER_CHANNEL}
    New Page    ${BASE_URL}/lab

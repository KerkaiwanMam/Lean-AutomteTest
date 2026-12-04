*** Settings ***
Documentation       Layer: core — opening and closing the browser. Knows nothing about any screen.
Resource            selenium.resource


*** Keywords ***
Open App Browser
    [Documentation]    Headless Chrome by default (HEADLESS from resources/variables.py or the environment).
    ...    implicit_wait stays 0 s on purpose: it would silently add up with every explicit wait.
    [Arguments]    ${path}=/
    VAR    @{args}    --window-size=1280,900
    IF    ${HEADLESS}    VAR    @{args}    @{args}    --headless=new
    ${options}=    Evaluate    ";".join(f'add_argument("{a}")' for a in $args)
    Open Browser    ${BASE_URL}${path}    chrome    options=${options}

Go To Page
    [Arguments]    ${path}
    Go To    ${BASE_URL}${path}

Log In With Token
    [Documentation]    Why: logging in through the form in every test is slow and makes every UI test depend
    ...    on the login screen. Tests that are not ABOUT login get the session cookie from the API instead.
    [Arguments]    ${token}    ${path}=/
    Go To Page    /api/health
    Add Cookie    sl_token    ${token}    path=/
    Go To Page    ${path}

Capture Failure Evidence
    [Documentation]    Runs on every SeleniumLibrary failure (run_on_failure in selenium.resource).
    ...    Debug screenshots go to ${OUTPUT DIR}, never into an evidence folder handed to someone else.
    Run Keyword And Ignore Error    Capture Page Screenshot    failure-{index}.png

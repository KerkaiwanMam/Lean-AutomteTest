*** Settings ***
Documentation       Layer: page keywords for the Elements Lab (/lab).
Resource            ../core/core.resource
Resource            ../locators/lab_locators.resource


*** Keywords ***
Open Elements Lab
    Go To Page    /lab
    Wait Until Element Is Visible    ${START_LOADING}

Start Dynamic Loading
    Click When Ready    ${START_LOADING}

Loaded Text Should Be
    [Documentation]    Wait for the RESULT (the text), not for the spinner to appear: the spinner may come
    ...    and go between two polls, and "spinner gone" alone cannot tell success from "not started yet".
    [Arguments]    ${expected}
    Wait Until Element Is Visible    ${LOADED_TEXT}    timeout=${LAB_LOADING_TIMEOUT}
    Element Text Should Be    ${LOADED_TEXT}    ${expected}
    Element Should Not Be Visible    ${LOADING_SPINNER}

Click Delayed Button
    Wait Until Element Is Enabled    ${DELAYED_ENABLE}    timeout=${LAB_LOADING_TIMEOUT}
    Click Element    ${DELAYED_ENABLE}
    Element Text Should Be    ${DELAYED_ENABLE}    Clicked!

Late Element Should Appear
    Wait Until Page Contains Element    ${APPEARED_TEXT}    timeout=${LAB_LOADING_TIMEOUT}
    Element Text Should Be    ${APPEARED_TEXT}    I have appeared!

Run Progress Until Complete
    Click When Ready    ${START_PROGRESS}
    Wait Until Element Contains    ${PROGRESS_TEXT}    Complete!    timeout=${LAB_LOADING_TIMEOUT}

Save Changes Should Count Clicks
    [Arguments]    ${times}
    FOR    ${i}    IN RANGE    ${times}
        Click When Ready    ${SAVE_CHANGES_BUTTON}
    END
    Element Text Should Be    ${SAVE_CLICKS}    ${times}

Type Nickname
    [Arguments]    ${nickname}
    Input Text    ${NICKNAME_INPUT}    ${nickname}
    Textfield Value Should Be    ${NICKNAME_INPUT}    ${nickname}

Transient Toast Should Say
    [Arguments]    ${message}
    Click When Ready    ${SHOW_TOAST}
    Wait Until Element Is Visible    css:[data-testid="toast"]
    Element Should Contain    css:[data-testid="toast"]    ${message}

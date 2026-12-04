*** Settings ***
Documentation       Layer: page keywords for /login. Knows the form; knows nothing about tests or flows.
Resource            ../core/core.resource
Resource            ../locators/login_locators.resource


*** Keywords ***
Submit Login Form
    [Arguments]    ${username}    ${password}
    Go To Page    /login
    Wait Until Element Is Visible    ${LOGIN_USERNAME}
    Input Text    ${LOGIN_USERNAME}    ${username}
    # Input Password does not write the value to the log, Input Text does
    Input Password    ${LOGIN_PASSWORD}    ${password}
    Click When Ready    ${LOGIN_BUTTON}

Logged In User Should Be
    [Arguments]    ${username}
    Wait Until Element Is Visible    ${NAV_USERNAME}
    Element Should Contain    ${NAV_USERNAME}    ${username}

Login Error Should Be
    [Arguments]    ${message}
    Wait Until Element Is Visible    ${LOGIN_ERROR}
    Element Text Should Be    ${LOGIN_ERROR}    ${message}

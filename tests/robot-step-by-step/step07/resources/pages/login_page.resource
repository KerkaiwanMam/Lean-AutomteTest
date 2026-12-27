*** Settings ***
Documentation       หน้า /login: locator และการกระทำบนหน้านี้อยู่ที่นี่ที่เดียว
Resource            ../common.resource


*** Variables ***
${USERNAME_FIELD}   id=username
${PASSWORD_FIELD}   id=password
${LOGIN_BUTTON}     data-testid=login-button
${LOGIN_ERROR}      data-testid=login-error
${NAV_USERNAME}     data-testid=nav-username


*** Keywords ***
Submit Credentials
    [Arguments]    ${username}    ${password}
    Fill Text    ${USERNAME_FIELD}    ${username}
    Fill Secret    ${PASSWORD_FIELD}    $password
    Click    ${LOGIN_BUTTON}

Logged In User Should Be
    [Arguments]    ${username}
    Get Text    ${NAV_USERNAME}    contains    ${username}

Login Should Fail With
    [Arguments]    ${message}
    Get Text    ${LOGIN_ERROR}    ==    ${message}
    Get Url    contains    /login

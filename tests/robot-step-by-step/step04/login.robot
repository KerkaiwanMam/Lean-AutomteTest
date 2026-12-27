*** Settings ***
Documentation       Login tests ทั้งหมดอยู่ในไฟล์เดียว: ยังไม่แยกไฟล์
Library             Browser
Suite Setup         New Browser    chromium    headless=True    channel=chrome
Suite Teardown      Close Browser
Test Setup          New Page    ${BASE_URL}/login
Test Teardown       Close Context
Test Tags           login


*** Variables ***
${BASE_URL}         http://localhost:3000
${USERNAME_FIELD}   id=username
${PASSWORD_FIELD}   id=password
${LOGIN_BUTTON}     data-testid=login-button
${LOGIN_ERROR}      data-testid=login-error
${NAV_USERNAME}     data-testid=nav-username


*** Test Cases ***
Customer Can Log In
    [Tags]    smoke
    Submit Credentials    customer    Passw0rd!
    Logged In User Should Be    customer

Wrong Password Is Rejected
    [Tags]    negative
    Submit Credentials    customer    wrong-password
    Login Should Fail With    Invalid username or password

Locked Account Is Rejected
    [Tags]    negative
    Submit Credentials    locked    Passw0rd!
    Login Should Fail With    Account is locked. Please contact support.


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

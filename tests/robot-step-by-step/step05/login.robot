*** Settings ***
Documentation       ไฟล์ test เหลือแค่ "ทดสอบอะไร"
Resource            resources/login_page.resource
Suite Setup         Open Test Browser
Suite Teardown      Close Browser
Test Setup          Open Page    /login
Test Teardown       Close Context
Test Tags           login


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

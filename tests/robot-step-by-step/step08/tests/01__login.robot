*** Settings ***
Resource            ../resources/pages/login_page.resource
Test Setup          Open Page    /login
Test Tags           login


*** Test Cases ***
Customer Can Log In
    [Tags]    smoke
    Submit Credentials    ${CUSTOMER}[username]    ${CUSTOMER}[password]
    Logged In User Should Be    ${CUSTOMER}[username]

Wrong Password Is Rejected
    [Tags]    negative
    Submit Credentials    ${CUSTOMER}[username]    wrong-password
    Login Should Fail With    Invalid username or password

Locked Account Is Rejected
    [Tags]    negative
    Submit Credentials    ${LOCKED}[username]    ${LOCKED}[password]
    Login Should Fail With    Account is locked. Please contact support.

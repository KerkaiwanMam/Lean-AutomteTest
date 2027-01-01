*** Settings ***
Documentation       Session management (Module 12 §9): where the login lives, how to get it without the login form,
...                 and when a saved session stops working.
Resource            ../../resources/common.resource
Resource            ../../resources/pages/login_page.resource
Suite Setup         Open ShopLab Browser
Test Setup          Create Customer For Test
Test Teardown       Close Context    ALL
Test Tags           ui    session


*** Test Cases ***
Cookie From The API Is Enough To Be Logged In
    [Tags]    smoke
    Open Page As User    ${user}
    Logged In User Should Be    ${user}[username]
    ${cookie}=    Get Cookie    sl_token
    Should Be True    $cookie['value']

A New Context Starts Logged Out
    [Documentation]    Contexts share nothing, so the next test never inherits this login.
    Open Page As User    ${user}
    New ShopLab Page    /
    Get Element Count    ${NAV_USERNAME}    ==    0

Two Users Work In One Test
    [Documentation]    One context per user; ``Switch Context`` changes whose browser the keywords act on.
    ${first}=    Open Page As User    ${user}
    ${other}=    Create Test User
    Open Page As User    ${other}
    Logged In User Should Be    ${other}[username]
    Switch Context    ${first}
    Logged In User Should Be    ${user}[username]

Saved Session Opens A Logged In Page
    Open Page As User    ${user}
    ${state}=    Save Storage State
    Close Context
    Open Page With Saved Session    ${state}
    Logged In User Should Be    ${user}[username]

Saved Session Stops Working After Logout
    [Documentation]    REQ-AUTH-06: logout revokes the token on the server. The file still looks valid, the session is not.
    [Tags]    REQ-AUTH-06
    Open Page As User    ${user}
    ${state}=    Save Storage State
    Log Out
    Open Page With Saved Session    ${state}    /cart
    Get Url    contains    /login?next=


*** Keywords ***
Create Customer For Test
    ${new_user}=    Create Test User
    VAR    ${user}    ${new_user}    scope=TEST

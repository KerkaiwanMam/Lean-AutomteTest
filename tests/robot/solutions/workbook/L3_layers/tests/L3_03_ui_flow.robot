*** Settings ***
Documentation       Workbook 3.3–3.4 — the layered architecture in use (handbook chapter 8).
...                 Test → flows → pages → core → locators. A test case holds no locator and no URL.
Resource            ../pages/login_keywords.resource
Resource            ../flows/shopping_flow.resource
Variables           ../../../../resources/variables.py
Suite Setup         Open App Browser    /login
Suite Teardown      Close All Browsers
Test Setup          Delete All Cookies
Test Tags           workbook    level3    ui    selenium


*** Test Cases ***
Customer Logs In Through The Form
    [Tags]    REQ-AUTH-01
    Submit Login Form    ${CUSTOMER}[username]    ${CUSTOMER}[password]
    Logged In User Should Be    ${CUSTOMER}[username]

Wrong Password Shows The Generic Message
    [Tags]    REQ-AUTH-03
    ${user}=    Create Test User
    Submit Login Form    ${user}[username]    not-the-password
    Login Error Should Be    Invalid username or password

Customer Adds A Book And The Badge Counts It
    [Tags]    REQ-CRT
    Fresh Customer Opens The Catalogue
    Customer Adds Product By Name    Testing    Agile Testing
    Cart Count Should Be    1

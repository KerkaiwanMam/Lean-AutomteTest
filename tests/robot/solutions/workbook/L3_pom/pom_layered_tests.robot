*** Settings ***
Documentation       Workbook 3.6 — style 3: the same 4 tests, reusing the layered resources built in 3.4
...                 (L3_layers/: locators → core → pages). Nothing new was written for this style except
...                 one locator and one keyword for the field errors (the 3.4 tests never needed them).
Resource            ../L3_layers/pages/login_keywords.resource
Variables           ../../../resources/variables.py
Suite Setup         Open App Browser    /login
Suite Teardown      Close All Browsers
Test Setup          Delete All Cookies
Test Tags           workbook    level3    ui    selenium    pom


*** Test Cases ***
Customer Logs In
    Submit Login Form    ${CUSTOMER}[username]    ${CUSTOMER}[password]
    Logged In User Should Be    ${CUSTOMER}[username]

Locked Account Gets The Locked Message
    # The seeded user "locked" has the same demo password as "customer"
    Submit Login Form    locked    ${CUSTOMER}[password]
    Login Error Should Be    Account is locked. Please contact support.

Unknown User Gets The Generic Message
    Submit Login Form    nobody-${{ __import__("uuid").uuid4().hex[:8] }}    not-the-password
    Login Error Should Be    Invalid username or password

Empty Form Shows Required Messages
    Submit Empty Login Form
    Field Error Should Be    username    Username is required
    Field Error Should Be    password    Password is required

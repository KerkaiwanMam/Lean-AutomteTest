*** Settings ***
Documentation       Workbook 3.6 — style 2: the same 4 tests as exercises/L3_pom/flat_login.robot,
...                 with the login page as a Python class (LoginPage.py).
Library             SeleniumLibrary    timeout=10s    implicit_wait=0s
Library             LoginPage.py
Variables           ../../../resources/variables.py
Suite Setup         Open Login Browser
Suite Teardown      Close All Browsers
Test Setup          Delete All Cookies
Test Tags           workbook    level3    ui    selenium    pom


*** Test Cases ***
Customer Logs In
    Log In As    ${CUSTOMER}[username]    ${CUSTOMER}[password]
    Logged In User Should Be    ${CUSTOMER}[username]

Locked Account Gets The Locked Message
    # The seeded user "locked" has the same demo password as "customer"
    Log In As    locked    ${CUSTOMER}[password]
    Login Error Should Be    Account is locked. Please contact support.

Unknown User Gets The Generic Message
    Log In As    nobody-${{ __import__("uuid").uuid4().hex[:8] }}    not-the-password
    Login Error Should Be    Invalid username or password

Empty Form Shows Required Messages
    Submit Empty Form
    Field Error Should Be    username    Username is required
    Field Error Should Be    password    Password is required


*** Keywords ***
Open Login Browser
    VAR    ${options}    add_argument("--window-size=1280,900")
    IF    ${HEADLESS}    VAR    ${options}    ${options};add_argument("--headless=new")
    Open Browser    ${BASE_URL}/login    chrome    options=${options}

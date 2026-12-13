*** Settings ***
Documentation       Workbook Exercise 3.6 — STARTER, style 1 of 3: "flat". Every test holds its own locators
...                 and steps. It passes, and for 4 tests it is even easy to read. Your job: write the SAME
...                 4 tests as a Python Page Object (style 2) and with the layered resources of 3.4 (style 3),
...                 then measure the three styles (see the workbook). Run from tests/robot:
...                 robot --outputdir results/ex3-6 exercises/L3_pom/flat_login.robot
Library             SeleniumLibrary    timeout=10s    implicit_wait=0s
Variables           ../../resources/variables.py
Suite Setup         Open Login Browser
Suite Teardown      Close All Browsers
Test Setup          Delete All Cookies


*** Test Cases ***
Customer Logs In
    Go To    ${BASE_URL}/login
    Wait Until Element Is Visible    css:[data-testid="username"]
    Input Text    css:[data-testid="username"]    ${CUSTOMER}[username]
    Input Password    css:[data-testid="password"]    ${CUSTOMER}[password]
    Click Button    css:[data-testid="login-button"]
    Wait Until Element Is Visible    css:[data-testid="nav-username"]
    Element Should Contain    css:[data-testid="nav-username"]    ${CUSTOMER}[username]

Locked Account Gets The Locked Message
    # The seeded user "locked" has the same demo password as "customer"
    Go To    ${BASE_URL}/login
    Wait Until Element Is Visible    css:[data-testid="username"]
    Input Text    css:[data-testid="username"]    locked
    Input Password    css:[data-testid="password"]    ${CUSTOMER}[password]
    Click Button    css:[data-testid="login-button"]
    Wait Until Element Is Visible    css:[data-testid="login-error"]
    Element Text Should Be    css:[data-testid="login-error"]    Account is locked. Please contact support.

Unknown User Gets The Generic Message
    Go To    ${BASE_URL}/login
    Wait Until Element Is Visible    css:[data-testid="username"]
    Input Text    css:[data-testid="username"]    nobody-${{ __import__("uuid").uuid4().hex[:8] }}
    Input Password    css:[data-testid="password"]    not-the-password
    Click Button    css:[data-testid="login-button"]
    Wait Until Element Is Visible    css:[data-testid="login-error"]
    Element Text Should Be    css:[data-testid="login-error"]    Invalid username or password

Empty Form Shows Required Messages
    Go To    ${BASE_URL}/login
    Wait Until Element Is Visible    css:[data-testid="username"]
    Click Button    css:[data-testid="login-button"]
    Wait Until Element Contains    css:[data-testid="error-username"]    Username is required
    Element Text Should Be    css:[data-testid="error-password"]    Password is required


*** Keywords ***
Open Login Browser
    VAR    ${options}    add_argument("--window-size=1280,900")
    IF    ${HEADLESS}    VAR    ${options}    ${options};add_argument("--headless=new")
    Open Browser    ${BASE_URL}/login    chrome    options=${options}

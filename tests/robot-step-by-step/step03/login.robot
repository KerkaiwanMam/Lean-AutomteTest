*** Settings ***
Library             Browser
Suite Setup         New Browser    chromium    headless=True    channel=chrome
Suite Teardown      Close Browser
Test Setup          New Page    http://localhost:3000/login
Test Teardown       Close Context


*** Test Cases ***
Customer Can Log In
    Fill Text    id=username    customer
    Fill Secret    id=password    $PASSWORD
    Click    data-testid=login-button
    Get Text    data-testid=nav-username    contains    customer


*** Variables ***
${PASSWORD}         Passw0rd!

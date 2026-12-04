*** Settings ***
Documentation    Workbook Exercise 5.1 — STARTER. Each test either passes only sometimes, or fails for a reason
...    that has nothing to do with ShopLab being wrong. Find the cause of each one (handbook chapter 12), fix it, and prove the fix:
...    robot --randomize tests --outputdir results/ex5 exercises/L5_flaky.robot      (5 runs in a row, all green)
...    robot -t "Cart Has One Item" --outputdir results/ex5 exercises/L5_flaky.robot  (each test alone, green)
Resource    ../resources/api/shoplab_api.resource
Suite Setup    Shared Customer



*** Test Cases ***
Add One Item
    Add To Cart Via API    BOOK-002    1    alias=shared

Cart Has One Item
    ${resp}=    GET On Session    shared    /api/cart    expected_status=200
    Length Should Be    ${resp.json()}[items]    1

Flaky Dependency Answers
    ${resp}=    GET On Session    shared    /api/lab/flaky    expected_status=200
    Should Be Equal    ${resp.json()}[message]    Flaky endpoint succeeded

Retry Until The Cart Has Two Items
    Wait Until Keyword Succeeds    3x    0.5s    Add Then Expect Two Items

Slow Endpoint Is Fast Enough
    ${resp}=    GET On Session    shared    /api/lab/delay    params=ms=1500    timeout=1
    Should Be Equal As Integers    ${resp.json()}[ms]    1500


*** Keywords ***
Shared Customer
    ${user}=    Create Test User
    Login Via API    ${user}    alias=shared

Add Then Expect Two Items
    Add To Cart Via API    HOME-005    1    alias=shared
    ${resp}=    GET On Session    shared    /api/cart    expected_status=200
    ${qty}=    Evaluate    sum(i['qty'] for i in $resp.json()['items'])
    Should Be Equal As Integers    ${qty}    2

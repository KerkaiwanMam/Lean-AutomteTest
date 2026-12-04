*** Settings ***
Documentation       Workbook 2.3 — the real order of setup and teardown, and why teardown is for cleaning up,
...                 not for checking results (handbook chapter 7). Read the "ORDER" lines in log.html.
Resource            ../../resources/api/shoplab_api.resource
Suite Setup         Suite Arrange
Suite Teardown      Log    ORDER 6: suite teardown — runs once, after every test
Test Setup          Test Arrange
Test Teardown       Test Cleanup
Test Tags           workbook    level2    api


*** Test Cases ***
Cart Starts With The Item From Test Setup
    Log    ORDER 3: test body
    ${resp}=    GET On Session    owner    /api/cart    expected_status=200
    Length Should Be    ${resp.json()}[items]    1

Every Test Gets A Fresh Cart Because Teardown Emptied The Previous One
    ${resp}=    GET On Session    owner    /api/cart    expected_status=200
    Length Should Be    ${resp.json()}[items]    1    msg=Test Teardown did not clear the cart of the previous test

Keyword Teardown Runs Even When The Keyword Fails
    VAR    ${CLEANED}    ${False}    scope=TEST
    Run Keyword And Expect Error    Planned failure    Keyword That Fails But Cleans Up
    Should Be True    ${CLEANED}    msg=[Teardown] of the keyword did not run after the failure


*** Keywords ***
Suite Arrange
    Log    ORDER 1: suite setup — runs once
    ${user}=    Create Test User
    Login Via API    ${user}    alias=owner

Test Arrange
    Log    ORDER 2: test setup — before every test
    Add To Cart Via API    BOOK-002    1    alias=owner

Test Cleanup
    [Documentation]    Cleanup only. A failed check here marks the test failed, but it is reported as a
    ...    teardown failure and hides what the test itself was about — keep assertions in the test body.
    Log    ORDER 4: test teardown — runs even if the test failed
    DELETE On Session    owner    /api/cart    expected_status=any

Keyword That Fails But Cleans Up
    Fail    Planned failure
    [Teardown]    Mark Cleaned

Mark Cleaned
    Log    ORDER 5: keyword teardown — runs after the keyword failed
    VAR    ${CLEANED}    ${True}    scope=TEST

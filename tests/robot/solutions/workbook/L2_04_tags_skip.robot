*** Settings ***
Documentation       Workbook 2.4 — tags select what runs; SKIP is a third status, not a quiet PASS
...                 (handbook chapter 7 and 17). Try these and write down the return code ($LASTEXITCODE):
...                 robot --include smoke solutions/workbook/L2_04_tags_skip.robot
...                 robot --include "api AND REQ-AUTH-03" solutions/workbook/L2_04_tags_skip.robot   (spaces: RF 7.5.1 warns about apiANDREQ-AUTH-03)
...                 robot --exclude slow solutions/workbook/L2_04_tags_skip.robot
...                 robot --variable TARGET_ENV:production solutions/workbook/L2_04_tags_skip.robot   (Skip If -> SKIP, rc 0)
...                 robot --skip known-issue solutions/workbook/L2_04_tags_skip.robot
Resource            ../../resources/api/shoplab_api.resource
Suite Setup         Create ShopLab Session
Test Tags           workbook    level2    api


*** Variables ***
${TARGET_ENV}       local


*** Test Cases ***
Health Endpoint Answers
    [Tags]    smoke
    ${resp}=    GET On Session    shoplab    /api/health    expected_status=200
    Should Be Equal    ${resp.json()}[status]    ok

Wrong Password And Unknown User Get The Same Message
    [Tags]    REQ-AUTH-03    security
    # A throwaway user, never the seeded "customer": 5 wrong passwords in a row lock a customer account
    # (REQ-AUTH-05), and a locked shared account breaks every other suite that logs in with it.
    ${user}=    Create Test User
    ${unknown}=    Login Message    nobody-${{ __import__('uuid').uuid4().hex[:8] }}    whatever
    ${wrong}=    Login Message    ${user}[username]    wrong-password
    Should Be Equal    ${unknown}    ${wrong}    msg=Login errors reveal whether the user exists (BUG-13)

Test Hooks Exist Only Outside Production
    [Tags]    environment
    Skip If    '${TARGET_ENV}' == 'production'    Test hooks are disabled in production by design (LL-SEC-04)
    ${resp}=    POST On Session    shoplab    /api/test/users    json=${{ {} }}    expected_status=201
    Should Not Be Empty    ${resp.json()}[username]

Slow Endpoint Answers Within Five Seconds
    [Tags]    slow
    ${resp}=    GET On Session    shoplab    /api/lab/delay    params=ms=1500    expected_status=200    timeout=5
    Should Be Equal As Integers    ${resp.json()}[ms]    1500

Known Issue Is Tracked Not Hidden
    [Documentation]    A tag that matches --skip turns this test into SKIP in the report instead of
    ...    deleting it. Without --skip it runs and passes today.
    [Tags]    known-issue
    ${resp}=    GET On Session    shoplab    /api/categories    expected_status=200
    Length Should Be    ${resp.json()}[categories]    5


*** Keywords ***
Login Message
    [Arguments]    ${username}    ${password}
    ${resp}=    POST On Session    shoplab    /api/auth/login
    ...    json=${{ {"username": $username, "password": $password} }}    expected_status=401
    RETURN    ${resp.json()}[error][message]

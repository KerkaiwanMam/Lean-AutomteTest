*** Settings ***
Documentation       Workbook 2.5 — timeouts and keywords with the same name (handbook chapter 17).
...                 Expected messages are the ones Robot Framework 7.5.1 prints.
Resource            ../../resources/api/shoplab_api.resource
Resource            resources/wb_names_local.resource
Resource            resources/wb_names_staging.resource
Suite Setup         Create ShopLab Session
Test Tags           workbook    level2    api


*** Test Cases ***
Keyword Timeout Stops A Slow Call
    # Run Keyword And Expect Error does NOT catch a timeout (tried on RF 7.5.1: the test fails with
    # "Keyword timeout 1 second exceeded."). TRY/EXCEPT around the keyword that owns the timeout does.
    TRY
        Call Slow Endpoint With A One Second Budget
        Fail    The 3 s call finished inside a 1 s budget — the keyword timeout did not work
    EXCEPT    Keyword timeout 1 second exceeded.    AS    ${error}
        Log    Stopped as designed: ${error}
    END

Test Timeout Is Longer Than The Normal Call
    [Timeout]    10s
    ${resp}=    GET On Session    shoplab    /api/lab/delay    params=ms=500    expected_status=200
    Should Be Equal As Integers    ${resp.json()}[ms]    500

Two Resources With The Same Keyword Name Are Ambiguous
    Run Keyword And Expect Error    Multiple keywords with name 'Base Url Of Environment' found.*
    ...    Call The Ambiguous Name

Full Name Picks The Right One
    ${url}=    wb_names_local.Base Url Of Environment
    Should Start With    ${url}    http://localhost
    ${url}=    wb_names_staging.Base Url Of Environment
    Should Contain    ${url}    staging


*** Keywords ***
Call Slow Endpoint With A One Second Budget
    [Documentation]    The endpoint takes 3 s. The budget of 1 s makes the keyword fail fast instead of
    ...    letting the whole run hang.
    [Timeout]    1s
    GET On Session    shoplab    /api/lab/delay    params=ms=3000    expected_status=200

Call The Ambiguous Name
    [Documentation]    The ambiguous call on purpose. Tagged robot:no-dry-run because --dryrun validates the
    ...    name even inside Run Keyword And Expect Error and would fail the pre-commit gate (User Guide 3.5.6).
    [Tags]    robot:no-dry-run
    Base Url Of Environment

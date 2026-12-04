*** Settings ***
Documentation       Workbook 2.2 — WHILE with a ceiling, and TRY/EXCEPT that catches only what you expect
...                 (handbook chapter 6). GET /api/lab/flaky fails every other call on purpose.
Resource            ../../resources/api/shoplab_api.resource
Suite Setup         Create ShopLab Session
Test Tags           workbook    level2    api


*** Variables ***
# The flaky endpoint fails every second call, so 3 attempts are always enough.
# A ceiling far above that would hide a real outage behind a long, silent loop.
${MAX_ATTEMPTS}     3


*** Test Cases ***
WHILE Polls Until The Dependency Answers
    VAR    ${attempt}    0
    VAR    ${status}    0
    WHILE    ${status} != 200    limit=${MAX_ATTEMPTS}
    ...    on_limit_message=/api/lab/flaky did not answer 200 in ${MAX_ATTEMPTS} attempts — check the server log
        VAR    ${attempt}    ${{ ${attempt} + 1 }}
        ${resp}=    GET On Session    shoplab    /api/lab/flaky    expected_status=anything
        VAR    ${status}    ${resp.status_code}
        IF    ${status} != 200    Log    Attempt ${attempt}: HTTP ${status} — retrying    level=WARN
    END
    Should Be Equal    ${resp.json()}[message]    Flaky endpoint succeeded

TRY EXCEPT Catches Only The Expected Error
    # Call until one call fails, then prove the failure is the one we expect (HTTP 500 FLAKY).
    VAR    ${caught}    ${False}
    FOR    ${i}    IN RANGE    ${MAX_ATTEMPTS}
        TRY
            GET On Session    shoplab    /api/lab/flaky    expected_status=200
        EXCEPT    *500*    type=glob    AS    ${error}
            Should Contain    ${error}    500
            VAR    ${caught}    ${True}
            BREAK
        END
    END
    Should Be True    ${caught}    msg=Expected one HTTP 500 within ${MAX_ATTEMPTS} calls

TRY FINALLY Always Cleans Up
    ${user}=    Create Test User
    Login Via API    ${user}    alias=cleanup
    TRY
        Add To Cart Via API    BOOK-001    1    alias=cleanup
        ${resp}=    GET On Session    cleanup    /api/cart    expected_status=200
        Length Should Be    ${resp.json()}[items]    1
    FINALLY
        DELETE On Session    cleanup    /api/cart    expected_status=any
    END
    ${resp}=    GET On Session    cleanup    /api/cart    expected_status=200
    Length Should Be    ${resp.json()}[items]    0

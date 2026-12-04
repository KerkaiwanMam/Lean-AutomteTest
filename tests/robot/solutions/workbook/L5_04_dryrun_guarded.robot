*** Settings ***
Documentation       Workbook 5.4 — reference fix of exercises/L5_dryrun_hole.robot (handbook chapter 14).
...                 (1) "Get Prodcut Id By Sku" inside EXCEPT: --dryrun does not check keywords inside TRY/EXCEPT
...                     (tried on RF 7.5.1: a typo there passes dry run with rc 0; the same typo outside TRY
...                     fails it). Fixed spelling.
...                 (2) ${PRICE_CHECK} held "Price Shuold Be Positive": a keyword name in a variable is never
...                     checked by --dryrun. Fixed, AND guarded with Keyword Should Exist in Suite Setup, so a
...                     future typo fails in the first second instead of after the slow part of the run.
...                 (3) The whole project: solutions/workbook/tools/check_keyword_calls.py reads every
...                     .robot/.resource file and reports calls to keywords that exist nowhere — TRY blocks included.
Resource            ../../resources/api/shoplab_api.resource
Suite Setup         Check Dynamic Keywords Then Connect
Test Tags           workbook    level5    api


*** Variables ***
${PRICE_CHECK}      Price Should Be Positive


*** Test Cases ***
Product Price Is Positive Even When Lookup Fails
    TRY
        ${id}=    Get Product Id By Sku    BOOK-001
    EXCEPT    AS    ${error}
        Log    lookup failed: ${error}    level=WARN
        ${id}=    Get Product Id By Sku    BOOK-002
    END
    Run Keyword    ${PRICE_CHECK}    ${id}


*** Keywords ***
Check Dynamic Keywords Then Connect
    [Documentation]    Every keyword called by name-in-a-variable is checked here, before any real work.
    Keyword Should Exist    ${PRICE_CHECK}
    Create ShopLab Session

Price Should Be Positive
    [Arguments]    ${product_id}
    ${resp}=    GET On Session    shoplab    /api/products/${product_id}    expected_status=200
    Should Be True    ${resp.json()}[price] > 0

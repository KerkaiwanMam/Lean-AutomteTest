*** Settings ***
Documentation    Workbook Exercise 5.4 — STARTER. "robot --dryrun" says this file is fine. It is not:
...    two keyword names are misspelled, and both sit where --dryrun does not look
...    (inside TRY/EXCEPT, and a name held in a variable). Handbook chapter 14.
...    1) robot --dryrun exercises/L5_dryrun_hole.robot          -> PASS (that is the trap)
...    2) find both mistakes without opening a browser or calling the API
...    3) close the hole for good: a guard in the suite, and a checker script for the whole project
Resource    ../resources/api/shoplab_api.resource
Suite Setup    Create ShopLab Session


*** Variables ***
${PRICE_CHECK}    Price Shuold Be Positive


*** Test Cases ***
Product Price Is Positive Even When Lookup Fails
    TRY
        ${id}=    Get Product Id By Sku    BOOK-001
    EXCEPT    AS    ${error}
        Log    lookup failed: ${error}    level=WARN
        ${id}=    Get Prodcut Id By Sku    BOOK-002
    END
    Run Keyword    ${PRICE_CHECK}    ${id}


*** Keywords ***
Price Should Be Positive
    [Arguments]    ${product_id}
    ${resp}=    GET On Session    shoplab    /api/products/${product_id}    expected_status=200
    Should Be True    ${resp.json()}[price] > 0

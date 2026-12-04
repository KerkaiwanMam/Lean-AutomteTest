*** Settings ***
Documentation       Workbook 1.1 — reference fix of exercises/L1_broken_syntax.robot (handbook chapter 3).
...                 Fixes, as RF 7.5.1 reports them in --dryrun:
...                 (1) "Resource ../..." with ONE space is one cell -> "Non-existing setting" error;
...                 (2) "${id}= Get Product Id By Sku ${SKU}" with single spaces is one keyword name;
...                 (3) an argument on the next line needs "..." or it becomes a keyword call;
...                 (4) comments start with "#" — "//" is read as a keyword name;
...                 (5) "*** Keyword ***" (singular) is deprecated -> WARN; use "*** Keywords ***".
...                 Two spaces are the minimum separator; four are the team convention.
Resource            ../../resources/api/shoplab_api.resource
Test Tags           workbook    level1    api


*** Variables ***
${SKU}      BOOK-001


*** Test Cases ***
Product Can Be Found By SKU
    Create ShopLab Session
    ${id}=    Get Product Id By Sku    ${SKU}
    Should Be True    ${id} > 0

Product Detail Has A Price
    Create ShopLab Session
    ${id}=    Get Product Id By Sku    ${SKU}
    ${resp}=    GET On Session    shoplab    /api/products/${id}
    ...    expected_status=200
    Should Be True    ${resp.json()}[price] > 0    msg=Price must be positive

Catalogue Lists Five Categories
    Create ShopLab Session
    ${resp}=    GET On Session    shoplab    /api/categories    expected_status=200
    Length Should Be    ${resp.json()}[categories]    5
    # the seed has books, electronics, fashion, home, sports


*** Keywords ***
Unused Helper
    Log    I am never called

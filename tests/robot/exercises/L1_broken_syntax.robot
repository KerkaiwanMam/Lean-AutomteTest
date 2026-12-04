*** Settings ***
Documentation    Workbook Exercise 1.1 — this file has 5 syntax mistakes. Fix them until
...    robot --dryrun passes and the suite passes against ShopLab.
...    Do NOT change what the tests check. Handbook chapter 3.
Resource ../resources/api/shoplab_api.resource


*** Variables ***
${SKU}    BOOK-001


*** Test Cases ***
Product Can Be Found By SKU
    Create ShopLab Session
    ${id}= Get Product Id By Sku ${SKU}
    Should Be True    ${id} > 0

Product Detail Has A Price
    Create ShopLab Session
    ${id}=    Get Product Id By Sku    ${SKU}
    ${resp}=    GET On Session    shoplab    /api/products/${id}
    expected_status=200
    Should Be True    ${resp.json()}[price] > 0    msg=Price must be positive

Catalogue Lists Five Categories
    Create ShopLab Session
    ${resp}=    GET On Session    shoplab    /api/categories    expected_status=200
    Length Should Be    ${resp.json()}[categories]    5
    // the seed has books, electronics, fashion, home, sports

*** Keyword ***
Unused Helper
    Log    I am never called

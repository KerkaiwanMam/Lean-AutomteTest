*** Settings ***
Documentation       Layer: flows — a sequence several tests share. Calls page keywords; owns no locator.
Resource            ../pages/catalog_keywords.resource
Resource            ../../../../resources/api/shoplab_api.resource


*** Keywords ***
Fresh Customer Opens The Catalogue
    [Documentation]    Arrange through the API (fast, no dependency on the login screen), then use the UI
    ...    only for what the test is about. Returns the user dictionary.
    ${user}=    Create Test User
    ${token}=    Login Via API    ${user}    alias=ui_user
    Log In With Token    ${token}    /
    RETURN    ${user}

Customer Adds Product By Name
    [Arguments]    ${search_term}    ${product_name}
    Search Catalogue For    ${search_term}
    Product Should Be Listed    ${product_name}
    Add Product To Cart    ${product_name}
    Toast Should Say    Added to cart

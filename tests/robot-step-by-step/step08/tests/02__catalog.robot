*** Settings ***
Resource            ../resources/pages/catalog_page.resource
Test Setup          Open Catalog
Test Tags           catalog


*** Test Cases ***
First Page Shows Eight Products
    [Tags]    smoke
    Product Count Should Be    8

Search Finds One Coffee Product
    Search Products    coffee
    Product Count Should Be    1

Prices Go Up When Sorted By Price
    Sort Products By    price_asc
    ${prices}=    Get Product Prices
    Prices Should Be In Ascending Order    ${prices}


*** Keywords ***
Open Catalog
    Open Page    /
    Wait For Product List

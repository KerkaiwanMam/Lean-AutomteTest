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

Books Category Shows Six Products
    Filter By Category    books
    Product Count Should Be    6


*** Keywords ***
Open Catalog
    Open Page    /
    Wait For Product List

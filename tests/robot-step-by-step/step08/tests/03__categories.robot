*** Settings ***
Documentation       Data-driven: keyword เดียว ข้อมูลหลายแถว แต่ละแถวเป็น 1 test
Resource            ../resources/pages/catalog_page.resource
Test Setup          Open Catalog
Test Template       Category Should Show Products
Test Tags           catalog    data-driven


*** Test Cases ***                CATEGORY       COUNT
Books Category                    books          6
Electronics Category              electronics    7
Home Category                     home           5


*** Keywords ***
Open Catalog
    Open Page    /
    Wait For Product List

Category Should Show Products
    [Arguments]    ${category}    ${count}
    Filter By Category    ${category}
    Product Count Should Be    ${count}

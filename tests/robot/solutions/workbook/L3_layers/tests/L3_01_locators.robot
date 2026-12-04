*** Settings ***
Documentation       Workbook 3.1 — locators that survive UI changes (handbook chapter 9), SeleniumLibrary.
...                 Run from tests/robot:  robot --outputdir results/wb3 solutions/workbook/L3_layers/tests
Resource            ../pages/lab_keywords.resource
Resource            ../pages/catalog_keywords.resource
Resource            ../flows/shopping_flow.resource
Suite Setup         Open App Browser    /lab
Suite Teardown      Close All Browsers
Test Tags           workbook    level3    ui    selenium


*** Test Cases ***
Dynamic Id Button Is Found By Its Text
    [Documentation]    id and class change on every load; the text and aria-label do not.
    Open Elements Lab
    Save Changes Should Count Clicks    2
    Reload Page
    Save Changes Should Count Clicks    1

Dynamic Id Input Is Found By Its Aria Label
    Open Elements Lab
    Type Nickname    robot-tester

Exact Name Does Not Match Similar Names
    [Documentation]    contains(text(), "Testing") matches 3 books; normalize-space()= matches one.
    Go To Page    /
    Search Catalogue For    Testing
    ${loose}=    Get Element Count    xpath://a[@data-testid="product-name"][contains(text(), "Testing")]
    Should Be Equal As Integers    ${loose}    3
    ${exact}=    Get Element Count    ${{ $PRODUCT_NAME_EXACT.replace("{name}", "Agile Testing") }}
    Should Be Equal As Integers    ${exact}    1

Missing Product Gives A Message That Says What To Check
    Go To Page    /
    Search Catalogue For    Agile
    ${card}=    Product Card Locator    Lessons Learned in Software Testing
    Run Keyword And Expect Error    *0 matches*Check the locator*
    ...    Element Should Be Rendered    ${card}    Product card "Lessons Learned in Software Testing"

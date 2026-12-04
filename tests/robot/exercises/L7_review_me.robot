*** Settings ***
Documentation    Workbook Exercise 7.4 — CODE REVIEW STARTER. Do not run it; review it.
...    It contains at least 10 problems from the handbook's anti-pattern list (chapter 15) plus security
...    issues. Write a review comment for each: line, problem, why it hurts, what to write instead.
Library    SeleniumLibrary
Resource    ../resources/api/shoplab_api.resource


*** Variables ***
${ADMIN_PASSWORD}    Admin123!
${TIMEOUT}    30


*** Test Cases ***
Test 1
    Open Browser    http://localhost:3000/login    chrome
    Input Text    xpath:/html/body/main/div/form/div[1]/input    admin
    Input Text    xpath:/html/body/main/div/form/div[2]/input    ${ADMIN_PASSWORD}
    Click Element    xpath://button[contains(text(),'Log')]
    Sleep    5
    Page Should Contain    admin
    Close Browser

Check Orders
    Create ShopLab Session
    ${status}    ${resp}=    Run Keyword And Ignore Error    GET On Session    shoplab    /api/orders/1
    IF    '${status}' == 'FAIL'
        Log    no orders
    END

Products
    Create ShopLab Session
    ${resp}=    GET On Session    shoplab    /api/products?search=Testing
    Should Be True    ${resp.json()}[total] > 0
    ${resp}=    GET On Session    shoplab    /api/products?search=Mouse
    Should Be True    ${resp.json()}[total] > 0
    ${resp}=    GET On Session    shoplab    /api/products?search=Lamp
    Should Be True    ${resp.json()}[total] > 0

Export
    Create ShopLab Session
    ${resp}=    GET On Session    shoplab    /api/admin/products/export.csv    expected_status=anything
    IF    ${resp.status_code} != 200
        Pass Execution    export not available
    END
    Fail    Error


*** Keywords ***
Common Keyword
    [Arguments]    ${a}    ${b}    ${c}    ${d}    ${e}
    Go To    ${a}
    Input Text    ${b}    ${c}
    Click Element    ${d}
    Sleep    ${e}

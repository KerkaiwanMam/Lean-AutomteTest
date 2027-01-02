*** Settings ***
Documentation       Three ways Robot Framework moves a file: through the web page, through the API, and back again.
...                 Run from tests/robot with ShopLab running:  robot --outputdir results examples/send_files.robot
...                 It sits outside tests/ on purpose: it adds products, so it must not run next to the other suites.
Resource            ../resources/common.resource
Library             OperatingSystem
Suite Setup         Start From Seed Data
Suite Teardown      Reset ShopLab


*** Variables ***
${CSV_FILE}         ${CURDIR}/../data/import_products.csv


*** Test Cases ***
Send A CSV File Through The Web Page
    Open Page As User    ${ADMIN}    /admin
    Click    id=tab-products
    Upload File By Selector    id=import-file    ${CSV_FILE}
    Click    data-testid=import-button
    Get Text    data-testid=import-result    ==    Created 2, updated 0, errors 1: line 4 Invalid SKU

Send A CSV File Through The API
    Login Via API    ${ADMIN}    alias=admin
    ${file}=    Get File For Streaming Upload    ${CSV_FILE}
    ${files}=    Create Dictionary    file=${file}
    ${resp}=    POST On Session    admin    /api/admin/products/import    files=${files}    expected_status=200
    Should Be Equal As Integers    ${resp.json()}[errors][0][line]    4

Receive The Export As A File
    Login Via API    ${ADMIN}    alias=admin
    ${resp}=    GET On Session    admin    /api/admin/products/export.csv    expected_status=200
    Create Binary File    ${OUTPUT_DIR}/products.csv    ${resp.content}
    ${text}=    Get File    ${OUTPUT_DIR}/products.csv    encoding=UTF-8-SIG
    Should Contain    ${text}    HOME-901


*** Keywords ***
Start From Seed Data
    Reset ShopLab
    Open ShopLab Browser

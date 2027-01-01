*** Settings ***
Documentation       The libraries that come with Robot Framework, each used for a real check on the ShopLab API
...                 (Module 11 §10): BuiltIn, Collections, String, DateTime, OperatingSystem.
Resource            ../../resources/api/shoplab_api.resource
Library             Collections
Library             String
Library             DateTime
Library             OperatingSystem
Test Tags           api    stdlib


*** Test Cases ***
Order Number Carries Today's Business Date
    [Documentation]    String + DateTime: SL-YYYYMMDD-nnnn. The date in the number and ``createdAt`` must agree.
    Login As Fresh Customer
    # Not BOOK-002: orders_api.robot counts its stock, and pabot runs both suites at the same time.
    Add To Cart Via API    FASH-001    1
    ${order}=    Checkout Via API
    ${order_no}=    Set Variable    ${order.json()}[orderNo]
    Should Match Regexp    ${order_no}    ^SL-\\d{8}-\\d{4}$
    ${prefix}    ${date_part}    ${running_no}=    Split String    ${order_no}    -
    ${created}=    Convert Date    ${order.json()}[createdAt]    datetime    date_format=%Y-%m-%dT%H:%M:%S.%fZ
    Should Be Equal    ${date_part}    ${created.strftime('%Y%m%d')}
    # Time difference instead of "equals now": the two clocks never read the same millisecond.
    ${now}=    Get Current Date    UTC    result_format=datetime
    ${age}=    Subtract Date From Date    ${now}    ${created}
    Should Be True    -5 < ${age} < 60    Order timestamp is ${age} s away from the current time

Category Counts Add Up To The Catalogue
    [Documentation]    Collections: compare structures, not one field at a time.
    Create ShopLab Session
    ${categories}=    GET On Session    shoplab    /api/categories    expected_status=200
    ${names}=    Evaluate    [c['category'] for c in $categories.json()['categories']]
    ${expected}=    Create List    electronics    books    fashion    home    sports
    Lists Should Be Equal    ${names}    ${expected}    ignore_order=True
    ${total}=    Evaluate    sum(c['count'] for c in $categories.json()['categories'])
    ${products}=    GET On Session    shoplab    /api/products    expected_status=200
    Should Be Equal As Integers    ${total}    ${products.json()}[total]

Validation Error Names Every Wrong Field
    [Documentation]    Collections: a sub-dictionary check stays green when the API adds a new field.
    Create ShopLab Session
    ${params}=    Create Dictionary    page=0    sort=cheap
    ${resp}=    GET On Session    shoplab    /api/products    params=${params}    expected_status=400
    ${error}=    Set Variable    ${resp.json()}[error]
    ${expected}=    Create Dictionary    code=VALIDATION_ERROR
    Dictionary Should Contain Sub Dictionary    ${error}    ${expected}
    Dictionary Should Contain Key    ${error}[details]    page
    Dictionary Should Contain Key    ${error}[details]    sort

Product Export Is A Readable CSV File
    [Documentation]    OperatingSystem + String: keep the file as evidence in the output directory, then read it back.
    Login Via API    ${ADMIN}    alias=admin
    ${resp}=    GET On Session    admin    /api/admin/products/export.csv    expected_status=200
    ${file}=    Join Path    ${OUTPUT_DIR}    evidence    products.csv
    Create File    ${file}    ${resp.content.decode('utf-8')}
    ${text}=    Get File    ${file}    encoding=UTF-8-SIG    # the export starts with a BOM so that Excel shows Thai
    ${header}=    Get Line    ${text}    0
    Should Be Equal    ${header}    sku,name,name_th,category,price,stock,active
    ${books}=    Get Lines Matching Regexp    ${text}    ^BOOK-\\d{3},.*
    ${count}=    Get Line Count    ${books}
    Should Be Equal As Integers    ${count}    6


*** Keywords ***
Login As Fresh Customer
    ${user}=    Create Test User
    Login Via API    ${user}

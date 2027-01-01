*** Settings ***
Documentation       Contract tests: real responses against the schemas in /api/openapi.json (Module 13 §8).
...                 A schema check answers "is the SHAPE right?". It does not replace business assertions.
Resource            ../../resources/api/contract.resource
Suite Setup         Load ShopLab Contract
Test Tags           api    contract


*** Test Cases ***
Product Endpoints Follow The Contract
    [Tags]    smoke
    Create ShopLab Session
    ${list}=    GET On Session    shoplab    /api/products    expected_status=200
    Response Should Match Schema    ${list}    ProductList
    ${detail}=    GET On Session    shoplab    /api/products/${list.json()}[items][0][id]    expected_status=200
    Response Should Match Schema    ${detail}    Product

Cart, Quote And Order Follow The Contract
    ${user}=    Create Test User
    Login Via API    ${user}
    # Not BOOK-002: orders_api.robot counts its stock, and pabot runs both suites at the same time.
    ${cart}=    Add To Cart Via API    FASH-001    1
    Response Should Match Schema    ${cart}    Cart
    ${quote}=    POST On Session    shoplab    /api/cart/quote    json=${{ {"couponCode": "NOPE"} }}    expected_status=200
    # couponCode is null here. The contract allows it with "nullable: true" (OpenAPI 3.0).
    Should Be Equal    ${quote.json()}[couponCode]    ${None}
    Response Should Match Schema    ${quote}    Quote
    ${order}=    Checkout Via API
    Response Should Match Schema    ${order}    Order

Errors Follow The Contract Too
    Create ShopLab Session
    ${bad_query}=    GET On Session    shoplab    /api/products    params=pageSize=51    expected_status=400
    Response Should Match Schema    ${bad_query}    Error
    ${missing}=    GET On Session    shoplab    /api/products/99999    expected_status=404
    Response Should Match Schema    ${missing}    Error

Checker Reports Every Breaking Change At Once
    [Documentation]    Proves that the check can go red: the same response with three breaking changes.
    Create ShopLab Session
    ${resp}=    GET On Session    shoplab    /api/products    params=pageSize=1    expected_status=200
    ${body}=    Set Variable    ${resp.json()}
    ${product}=    Set Variable    ${body}[items][0]
    ${name}=    Pop From Dictionary    ${product}    name
    Set To Dictionary    ${product}    title=${name}    price=${{ str($product['price']) }}    category=toys
    TRY
        Json Should Match Schema    ${body}    ProductList
    EXCEPT    Response does not match schema 'ProductList'*    type=GLOB    AS    ${error}
        Should Contain    ${error}    3 problem(s)
        Should Contain    ${error}    $.items[0]: 'name' is a required property
        Should Contain    ${error}    $.items[0].category: 'toys' is not one of
        Should Contain    ${error}    $.items[0].price:
        Should Contain    ${error}    is not of type 'number'
    ELSE
        Fail    The contract check accepted a response with three breaking changes
    END

*** Settings ***
Documentation       Workbook 2.1 — IF and the three FOR loops you actually use (handbook chapter 6).
...                 Every category count from GET /api/categories must equal the product total of
...                 GET /api/products?category=... (REQ-CAT). In Bug Mode BUG-05 (pagination) does not affect
...                 this check because pageSize=50 returns everything on one page.
Resource            ../../resources/api/shoplab_api.resource
Suite Setup         Create ShopLab Session
Test Tags           workbook    level2    api


*** Test Cases ***
Every Category Count Matches Its Product List
    ${resp}=    GET On Session    shoplab    /api/categories    expected_status=200
    FOR    ${row}    IN    @{resp.json()}[categories]
        ${total}=    Product Total In Category    ${row}[category]
        Should Be Equal As Integers    ${total}    ${row}[count]
        ...    msg=Category ${row}[category]: /categories says ${row}[count], /products returns ${total}
    END

Out Of Stock Products Are Skipped With CONTINUE And Search Stops With BREAK
    ${resp}=    GET On Session    shoplab    /api/products    params=pageSize=50&sort=price_asc    expected_status=200
    VAR    ${first_in_stock}    ${None}
    FOR    ${p}    IN    @{resp.json()}[items]
        IF    ${p}[stock] == 0    CONTINUE
        VAR    ${first_in_stock}    ${p}
        BREAK
    END
    Should Not Be Equal    ${first_in_stock}    ${None}    msg=Every product is out of stock
    Should Be True    ${first_in_stock}[stock] > 0

FOR IN RANGE Walks Every Page
    VAR    @{seen}
    FOR    ${page}    IN RANGE    1    5
        ${resp}=    GET On Session    shoplab    /api/products    params=page=${page}&pageSize=8    expected_status=200
        FOR    ${p}    IN    @{resp.json()}[items]
            Append To List    ${seen}    ${p}[sku]
        END
    END
    Length Should Be    ${seen}    28
    List Should Not Contain Duplicates    ${seen}    msg=A product appeared on two pages (BUG-05)

FOR IN ZIP Pairs Two Lists
    VAR    @{skus}    BOOK-002    ELEC-003    BOOK-001
    VAR    @{expected}    50    0    0
    FOR    ${sku}    ${shipping}    IN ZIP    ${skus}    ${expected}
        Log    ${sku} should ship for ${shipping}
        Should Match Regexp    ${sku}    ^[A-Z]{4}-\\d{3}$
    END

IF ELSE IF ELSE Chooses A Path
    ${label}=    Price Band    1000
    Should Be Equal    ${label}    free-shipping
    ${label}=    Price Band    999
    Should Be Equal    ${label}    pays-shipping
    ${label}=    Price Band    0
    Should Be Equal    ${label}    invalid


*** Keywords ***
Product Total In Category
    [Arguments]    ${category}
    ${resp}=    GET On Session    shoplab    /api/products    params=category=${category}&pageSize=50    expected_status=200
    RETURN    ${resp.json()}[total]

Price Band
    [Arguments]    ${subtotal}
    IF    ${subtotal} >= 1000
        RETURN    free-shipping
    ELSE IF    ${subtotal} > 0
        RETURN    pays-shipping
    ELSE
        RETURN    invalid
    END

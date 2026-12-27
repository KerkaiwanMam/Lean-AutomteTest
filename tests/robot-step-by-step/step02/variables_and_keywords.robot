*** Variables ***
${SHOP_NAME}        ShopLab
${DISCOUNT}         10
@{CATEGORIES}       books    electronics    home
&{CUSTOMER}         username=customer    city=Bangkok


*** Test Cases ***
Scalar Variable
    Should Be Equal    ${SHOP_NAME}    ShopLab

List Variable
    Length Should Be    ${CATEGORIES}    3
    Should Be Equal    ${CATEGORIES}[0]    books

Dictionary Variable
    Should Be Equal    ${CUSTOMER}[city]    Bangkok

Keyword With Arguments And Return Value
    ${price}=    Price After Discount    200    ${DISCOUNT}
    Should Be Equal As Numbers    ${price}    180

Local Variable With VAR
    VAR    ${greeting}    Hello ${CUSTOMER}[username]
    Should Be Equal    ${greeting}    Hello customer


*** Keywords ***
Price After Discount
    [Arguments]    ${price}    ${percent}
    ${result}=    Evaluate    ${price} * (100 - ${percent}) / 100
    RETURN    ${result}

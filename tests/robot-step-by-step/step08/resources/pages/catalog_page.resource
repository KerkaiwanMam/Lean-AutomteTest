*** Settings ***
Documentation       หน้ารายการสินค้า (/)
Resource            ../common.resource
Library             Collections
Library             ../../libraries/price_tools.py


*** Variables ***
${SEARCH_INPUT}         data-testid=search-input
${SEARCH_BUTTON}        data-testid=search-button
${CATEGORY_SELECT}      data-testid=category-select
${SORT_SELECT}          data-testid=sort-select
${PRODUCT_CARD}         data-testid=product-card
${PRODUCT_PRICE}        data-testid=product-price
${RESULT_SUMMARY}       data-testid=result-summary
${LOADING}              data-testid=loading


*** Keywords ***
Wait For Product List
    Wait For Elements State    ${LOADING}    hidden
    Wait For Condition    Text    ${RESULT_SUMMARY}    !=    ${EMPTY}

Search Products
    [Arguments]    ${term}
    Fill Text    ${SEARCH_INPUT}    ${term}
    Click    ${SEARCH_BUTTON}
    Wait For Product List

Filter By Category
    [Arguments]    ${category}
    Select Options By    ${CATEGORY_SELECT}    value    ${category}
    Wait For Product List

Product Count Should Be
    [Arguments]    ${count}
    Get Element Count    ${PRODUCT_CARD}    ==    ${count}

Sort Products By
    [Arguments]    ${value}
    Select Options By    ${SORT_SELECT}    value    ${value}
    Wait For Product List

Get Product Prices
    ${elements}=    Get Elements    ${PRODUCT_PRICE}
    VAR    @{prices}
    FOR    ${element}    IN    @{elements}
        ${text}=    Get Text    ${element}
        ${price}=    Parse Price    ${text}
        Append To List    ${prices}    ${price}
    END
    RETURN    ${prices}

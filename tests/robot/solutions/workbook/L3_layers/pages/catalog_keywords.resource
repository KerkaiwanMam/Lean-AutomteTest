*** Settings ***
Documentation       Layer: page keywords for the catalogue (/) — search, find a card, add to cart.
Resource            ../core/core.resource
Resource            ../locators/catalog_locators.resource


*** Keywords ***
Search Catalogue For
    [Arguments]    ${term}
    Wait Until Element Is Visible    ${SEARCH_INPUT}
    Input Text    ${SEARCH_INPUT}    ${term}
    Click When Ready    ${SEARCH_BUTTON}
    ${count}=    Wait Until Count Is Stable    ${PRODUCT_CARDS}    minimum=0
    RETURN    ${count}

Product Card Locator
    [Documentation]    Builds the card locator from the visible product name (catalog_locators.resource).
    [Arguments]    ${name}
    RETURN    ${{ $PRODUCT_CARD_BY_NAME.replace("{name}", $name) }}

Product Should Be Listed
    [Arguments]    ${name}
    ${card}=    Product Card Locator    ${name}
    Element Should Be Rendered    ${card}    Product card "${name}"

Add Product To Cart
    [Arguments]    ${name}
    ${card}=    Product Card Locator    ${name}
    Element Should Be Rendered    ${card}    Product card "${name}"
    ${add}=    Set Variable    ${{ $ADD_TO_CART_BY_NAME.replace("{name}", $name) }}
    Click When Ready    ${add}

Cart Count Should Be
    [Arguments]    ${expected}
    Wait Until Element Contains    ${CART_COUNT}    ${expected}

Toast Should Say
    [Documentation]    The toast disappears after a few seconds: wait for it, read it, do not sleep before it.
    [Arguments]    ${message}
    Wait Until Element Is Visible    ${TOAST}
    Element Should Contain    ${TOAST}    ${message}

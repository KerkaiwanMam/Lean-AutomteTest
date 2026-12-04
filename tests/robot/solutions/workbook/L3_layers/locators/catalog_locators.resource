*** Settings ***
Documentation       Layer: locators — data only. Locators that need a value are built from a label
...                 with a ${...} placeholder instead of storing one locator per product.


*** Variables ***
${SEARCH_INPUT}             css:[data-testid="search-input"]
${SEARCH_BUTTON}            css:[data-testid="search-button"]
${PRODUCT_CARDS}            css:[data-testid="product-card"]
${RESULT_SUMMARY}           css:[data-testid="result-summary"]
${CART_COUNT}               css:[data-testid="cart-count"]
${TOAST}                    css:[data-testid="toast"]

# Exact match on the visible name. contains(text(), "Testing") would match 3 seeded books
# ("Agile Testing", "The Art of Software Testing", "Lessons Learned in Software Testing").
# normalize-space() also ignores leading/trailing spaces and line breaks in the HTML.
${PRODUCT_NAME_EXACT}       xpath://a[@data-testid="product-name"][normalize-space()="{name}"]
# The whole card of a product, found from its visible name, so "Add to cart" is the one inside THAT card
${PRODUCT_CARD_BY_NAME}     xpath://article[@data-testid="product-card"][.//a[@data-testid="product-name"][normalize-space()="{name}"]]
# Product names are put inside "...": a name that itself contains a double quote (27" 4K Monitor) needs
# XPath concat() — see the instructor key, Exercise 3.1 stretch.
${ADD_TO_CART_BY_NAME}      xpath://article[@data-testid="product-card"][.//a[@data-testid="product-name"][normalize-space()="{name}"]]//button[@data-testid="add-to-cart"]

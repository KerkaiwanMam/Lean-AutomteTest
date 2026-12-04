*** Settings ***
Documentation    Workbook Exercise 3.4 — STARTER. It passes most of the time, but every rule of handbook
...    chapters 8, 9 and 11 is broken. Refactor it into layers (locators/ core/ pages/ flows/ tests/)
...    WITHOUT changing what the three tests prove. Run from tests/robot:
...    robot --outputdir results/ex3 exercises/L3_flat_ui.robot
Library    SeleniumLibrary
Suite Setup    Open Browser    http://localhost:3000/login    chrome    options=add_argument("--headless=new")
Suite Teardown    Close All Browsers


*** Test Cases ***
Login Works
    Go To    http://localhost:3000/login
    Input Text    xpath://form/div[1]/input    customer
    Input Text    xpath://form/div[2]/input    Passw0rd!
    Click Element    xpath://button[contains(text(),'Log')]
    Sleep    3
    Page Should Contain    customer

Add Agile Testing To Cart
    Go To    http://localhost:3000/
    Sleep    2
    Input Text    id:search    Testing
    Click Element    xpath://button[contains(text(),'Search')]
    Sleep    2
    Click Element    xpath:(//button[contains(@data-testid,'add')])[1]
    Sleep    1
    Page Should Contain    Added to cart

Lab Loading
    Go To    http://localhost:3000/lab
    Click Element    id:start-loading
    Sleep    3
    Element Should Contain    id:loaded-text    Hello World

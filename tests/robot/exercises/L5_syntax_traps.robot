*** Settings ***
Documentation       Workbook 5.5 — STARTER: six traps of Robot's own syntax, measured on RF 7.5.1.
...                 Every test was written by someone who believed it was correct. Before you change anything,
...                 run it and write for each test: symptom (what the log says) → real cause → fix → how you
...                 would have spotted it earlier. Run from tests/robot (ShopLab running):
...                 robot --outputdir results/ex5-5 exercises/L5_syntax_traps.robot
Library             SeleniumLibrary    implicit_wait=0s
Variables           ../resources/variables.py
Suite Setup         Open Lab Page
Suite Teardown      Close All Browsers


*** Variables ***
${TITLE}            Elements Lab
# Overall limit for slow results on the lab page (the API behind "Start" takes 2.5 s)
${TIMEOUT}          8s


*** Test Cases ***
1 Count The Cards With JavaScript
    ${cards}=    Execute Javascript    const cards = document.querySelectorAll('.card');    // every lab card
    ...    return cards.length;
    Should Be True    ${cards} >= 17    The lab has 17 cards, found ${cards}

2 Page Title Decides What To Check
    ${heading}=    Get Text    css:main h1
    IF    ${heading} == '${TITLE}'
        Log    On the Elements Lab
    END

3 Order Line Code Is Compared
    VAR    ${line_code}    007
    IF    ${line_code} == '007'    Log    Line 007 found

4 Two Steps In One Setup Line
    Run Keywords    Reload Page    and    Wait Until Element Is Visible    css:main h1

5 Slow Result Within The Overall Limit
    Start Loading And Wait For The Result    poll=0.5s

6 Account Row Decides The Next Step
    VAR    &{account}    number=100-200-10    status=Active
    IF    ${account}[status] == 'Active'    Log    Account is active


*** Keywords ***
Open Lab Page
    VAR    ${options}    add_argument("--window-size=1280,900")
    IF    ${HEADLESS}    VAR    ${options}    ${options};add_argument("--headless=new")
    Open Browser    ${BASE_URL}/lab    chrome    options=${options}

Start Loading And Wait For The Result
    [Documentation]    Clicks Start, then waits up to the suite-wide ${TIMEOUT} for the text to appear.
    [Arguments]    ${poll}=0.5s    ${timeout}=1s
    Click Button    id:start-loading
    # ${timeout} is meant for the button only: it must be clickable again within 1 s of the result
    Wait Until Element Is Visible    id:loaded-text    timeout=${TIMEOUT}
    Element Text Should Be    id:loaded-text    Hello World! Content loaded.

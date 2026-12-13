*** Settings ***
Documentation       Workbook 5.5 — solution. Each test keeps the starter's intent; the comment above each fix
...                 says what went wrong. Measured on RF 7.5.1 / SeleniumLibrary 6.9.0.
...                 Run from tests/robot:  robot --outputdir results/ex5-5s solutions/workbook/L5_05_syntax_traps_fixed.robot
Library             SeleniumLibrary    implicit_wait=0s
Variables           ../../resources/variables.py
Suite Setup         Open Lab Page
Suite Teardown      Close All Browsers
Test Tags           workbook    level5    syntax


*** Variables ***
${TITLE}            Elements Lab
# Overall limit for slow results on the lab page (the API behind "Start" takes 2.5 s)
${TIMEOUT}          8s


*** Test Cases ***
1 Count The Cards With JavaScript
    # The "..." lines reach SeleniumLibrary as separate pieces that it joins into ONE line of code, so a //
    # comment swallows everything after it — including "return". The keyword then returns None, silently.
    # Explain the code in [Documentation] or a Robot comment (#) instead of a JavaScript // comment.
    ${cards}=    Execute Javascript    const cards = document.querySelectorAll('.card');
    ...    return cards.length;
    Should Be True    $cards >= 17    The lab has 17 cards, found ${cards}

2 Page Title Decides What To Check
    # ${heading} is pasted into the expression as raw text: Elements Lab == 'Elements Lab' → SyntaxError.
    # $heading hands Python the value itself.
    ${heading}=    Get Text    css:main h1
    IF    $heading == $TITLE
        Log    On the Elements Lab
    END

3 Order Line Code Is Compared
    # ${line_code} becomes the Python literal 007 → "leading zeros ... are not permitted". A code like 10
    # would be worse: 10 == '10' compares a number with a string — False, the wrong branch, no error at all.
    VAR    ${line_code}    007
    IF    $line_code == '007'    Log    Line 007 found

4 Two Steps In One Setup Line
    # The separator must be AND in capitals, in its own cell. Without it Run Keywords treats EVERY cell as a
    # keyword name with no arguments: it runs Reload Page, then fails with "No keyword with name 'and' found".
    Run Keywords    Reload Page    AND    Wait Until Element Is Visible    css:main h1

5 Slow Result Within The Overall Limit
    Start Loading And Wait For The Result    poll=0.5s

6 Account Row Decides The Next Step
    # ${account}[status] is pasted as raw text Active → NameError. Robot's hint suggests "$account == ..."
    # which is NOT the fix: the item must be taken in Python syntax.
    VAR    &{account}    number=100-200-10    status=Active
    IF    $account['status'] == 'Active'    Log    Account is active


*** Keywords ***
Open Lab Page
    VAR    ${options}    add_argument("--window-size=1280,900")
    IF    ${HEADLESS}    VAR    ${options}    ${options};add_argument("--headless=new")
    Open Browser    ${BASE_URL}/lab    chrome    options=${options}

Start Loading And Wait For The Result
    [Documentation]    Clicks Start, then waits up to the suite-wide ${TIMEOUT} for the text to appear.
    ...    Variable names ignore case, spaces and underscores, so an argument called ${timeout} HIDES the
    ...    suite variable ${TIMEOUT} inside this keyword (the starter waited 1 s, not 8 s). Give the argument
    ...    a name that is really different.
    [Arguments]    ${poll}=0.5s    ${button_timeout}=1s
    Click Button    id:start-loading
    Wait Until Element Is Visible    id:loaded-text    timeout=${TIMEOUT}
    Element Text Should Be    id:loaded-text    Hello World! Content loaded.
    Wait Until Element Is Enabled    id:start-loading    timeout=${button_timeout}

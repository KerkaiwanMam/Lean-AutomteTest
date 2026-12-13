*** Settings ***
Documentation       Layer: page keywords for LoanLab Payment History. Knows this screen; knows nothing about
...                 how the data was made (the test arranges it through the API) or about other screens.
Resource            ../core/core.resource
Resource            ../locators/history_locators.resource
Library             Collections


*** Keywords ***
Open Payment History
    [Documentation]    Opens the history of one loan as the customer who owns it (token from the API login).
    [Arguments]    ${token}    ${loan_id}
    Log In With Token    ${token}    /loanlab/history?loanId=${loan_id}
    Wait Until Element Is Visible    ${HISTORY_LOAN_NO}

Filter History
    [Documentation]    ${type} / ${status} = the option text, or All. The screen shows NO signal while it
    ...    reloads after a filter change (intake form, section 4: risk recorded, testid requested), so the
    ...    checks after this keyword wait for their expected result instead of for "loading finished".
    [Arguments]    ${type}=All    ${status}=All
    Select From List By Label    ${HISTORY_TYPE_FILTER}    ${type}
    Select From List By Label    ${HISTORY_STATUS_FILTER}    ${status}

History Column Should Be
    [Documentation]    Compares one column of every row, in screen order, with the expected list.
    ...    Waits for the expected result (see Filter History) — up to the default timeout, not a fixed time.
    [Arguments]    ${column}    @{expected}
    Wait Until Keyword Succeeds    ${DEFAULT_TIMEOUT}    0.2s
    ...    Column Texts Should Be    ${column}    @{expected}

Column Texts Should Be
    [Arguments]    ${column}    @{expected}
    ${cells}=    Get WebElements    ${{ $HISTORY_COLUMN.replace('{column}', $column) }}
    ${texts}=    Evaluate    [c.text for c in $cells]
    Lists Should Be Equal    ${texts}    ${expected}    Column ${column}: expected ${expected}, the screen shows ${texts}

History Should Be Empty
    Wait Until Element Is Visible    ${HISTORY_EMPTY}
    Element Text Should Be    ${HISTORY_EMPTY}    No transactions found.
    Page Should Not Contain Element    ${HISTORY_ROWS}

Loan Summary Should Be
    [Arguments]    ${loan_no}    ${outstanding}
    Element Text Should Be    ${HISTORY_LOAN_NO}    ${loan_no}
    Element Text Should Be    ${HISTORY_OUTSTANDING}    ${outstanding}

History Row Should Show
    [Documentation]    Checks the cells of the row with this reference. Cell = data-testid of the column.
    [Arguments]    ${ref}    &{cells}
    VAR    ${row}    ${{ $HISTORY_ROW_BY_REF.replace('{ref}', $ref) }}
    Element Should Be Rendered    ${row}    History row "${ref}"
    FOR    ${testid}    ${text}    IN    &{cells}
        Element Text Should Be    ${row}//*[@data-testid="${testid}"]    ${text}
    END

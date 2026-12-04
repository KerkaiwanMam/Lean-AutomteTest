*** Settings ***
Documentation       Layer: core — waits that the library does not offer out of the box.
Resource            selenium.resource


*** Keywords ***
Wait Until Count Is Stable
    [Documentation]    Waits until the number of elements stops changing, not merely until one exists.
    ...    Why: a list that is still filling in passes "at least one is visible" too early.
    ...    Returns the stable count. Fails with every count it saw if the list never settles.
    [Arguments]    ${locator}    ${minimum}=1
    VAR    ${previous}    -1
    VAR    @{history}
    WHILE    True    limit=${STABLE_MAX_ROUNDS}
    ...    on_limit_message=Count of ${locator} never settled in ${STABLE_MAX_ROUNDS} rounds; counts seen: ${history}
        ${count}=    Get Element Count    ${locator}
        Evaluate    $history.append($count)
        IF    ${count} == ${previous} and ${count} >= ${minimum}    BREAK
        VAR    ${previous}    ${count}
        Sleep    ${STABLE_FOR}    reason=one more render cycle before comparing the count again
    END
    RETURN    ${count}

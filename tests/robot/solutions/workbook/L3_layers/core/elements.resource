*** Settings ***
Documentation       Layer: core — finding and checking elements with failure messages that say
...                 what broke, the evidence, and what to check next (handbook chapter 13).
Resource            selenium.resource


*** Keywords ***
Element Should Be Rendered
    [Documentation]    "Present in the DOM" and "visible on screen" are two different facts.
    ...    The failure message tells them apart, so the reader knows whether the locator or the page is wrong.
    [Arguments]    ${locator}    ${what}
    ${in_dom}=    Get Element Count    ${locator}
    IF    ${in_dom} == 0
        Fail    ${what} not found: 0 matches for ${locator}. Check the locator in the *_locators.resource file
        ...    first, then whether the page or data that shows it was loaded.
    END
    ${visible}=    Run Keyword And Return Status    Element Should Be Visible    ${locator}
    IF    not ${visible}
        Fail    ${what} is in the DOM (${in_dom} match(es)) but not visible. The locator is right — the page
        ...    state is wrong: a collapsed section, a modal on top, or a hidden duplicate.
    END

Click When Ready
    [Documentation]    Waits for the element to be visible AND enabled, then clicks. One place for the rule.
    [Arguments]    ${locator}    ${timeout}=${None}
    Wait Until Element Is Visible    ${locator}    timeout=${timeout}
    Wait Until Element Is Enabled    ${locator}    timeout=${timeout}
    Click Element    ${locator}

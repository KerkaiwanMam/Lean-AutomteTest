*** Settings ***
Documentation       Workbook 3.7 — STARTER locators for Elements Lab card 16 (/lab#locators).
...                 Each locator below was written in a hurry and hides a different trap. Some fail at once,
...                 some "work" because Selenium silently takes the first of several matches.
...                 Fix THIS file only — xpath_tests.robot stays as it is. Rules for your version:
...                 no absolute paths, no generated ids or data-v-* attributes, no position like td[4] unless the
...                 number is computed from a header name, and one comment per locator saying WHY.


*** Variables ***
# Copied with DevTools "Copy selector" on the day the test was written
${ACCOUNT_NO_INPUT}                 css:#ll-3f9a2c
# The form item whose label mentions Amount
${AMOUNT_INPUT}                     xpath://div[contains(@class,'ll-item')][.//span[contains(.,'Amount')]]//input
${CUSTOMER_NO_INPUT}                xpath://div[contains(@class,'ll-item')][span[normalize-space(.)='Customer no.']]//input
# The quick-search dialog has a Customer no. field too — same label, so same locator
${DIALOG_CUSTOMER_NO_INPUT}         ${CUSTOMER_NO_INPUT}
${TAB_BY_NAME}                      xpath://div[@role='tab'][normalize-space(text())='{name}']
${TAB_PANEL}                        xpath://div[@role='tabpanel']
${MENU_TITLE_BY_NAME}               xpath://li[contains(@class,'ll-sub')][.//span[normalize-space(.)='{name}']]/div
${MENU_LEAF_BY_NAME}                xpath://li[contains(@class,'ll-leaf')][normalize-space(.)='{name}']
${DETAILS_BUTTON_BY_ACCOUNT}        xpath://tr[td[contains(.,'{account}')]]//button
${STATUS_CELL_BY_ACCOUNT}           xpath://tr[td[contains(.,'{account}')]]/td[count(//th[contains(.,'Status')]/preceding-sibling::th)+1]
${READONLY_VALUE_BY_LABEL}          xpath://div[contains(@class,'ll-readonly')]//span[2]
${RESULT}                           id:ll-result
${RERENDER_BUTTON}                  id:ll-rerender
${OPEN_DIALOG_BUTTON}               id:ll-open-dialog
${CLOSE_DIALOG_BUTTON}              id:ll-dialog-close

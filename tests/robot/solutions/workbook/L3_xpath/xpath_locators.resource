*** Settings ***
Documentation       Workbook 3.7 — SOLUTION locators for Elements Lab card 16 (/lab#locators).
...                 Every locator is built from what the user sees (labels, header names, visible text),
...                 aims at the parent first and then the child, and is proved to match exactly 1 element.


*** Variables ***
# A form item is a div whose class LIST contains the word ll-item. contains(@class,'ll-item') would also
# match the container "ll-items" — that container holds every input, so "//input" under it finds all of them.
${ITEM}                             //div[contains(concat(' ', normalize-space(@class), ' '), ' ll-item ')]
# The page form and the dialog both have a "Customer no." item: scope by the region first.
${PAGE_FORM}                        //div[@class='ll-main']
${DIALOG}                           //div[@role='dialog']
# Label text is compared exactly (normalize-space trims the trailing space the page renders after labels).
# starts-with()/contains() would also hit "Amount due" and the Note text "Amount due is recalculated...".
# "\[" stops Robot from reading ${ITEM}[...] as item access on the variable.
${AMOUNT_INPUT}                     xpath:${PAGE_FORM}${ITEM}\[span[@class='ll-label'][normalize-space(.)='Amount']]//input
# The id changes on every render ("Re-render" = a new build), the label does not.
${ACCOUNT_NO_INPUT}                 xpath:${PAGE_FORM}${ITEM}\[span[@class='ll-label'][normalize-space(.)='Account no.']]//input
${CUSTOMER_NO_INPUT}                xpath:${PAGE_FORM}${ITEM}\[span[@class='ll-label'][normalize-space(.)='Customer no.']]//input
${DIALOG_CUSTOMER_NO_INPUT}         xpath:${DIALOG}${ITEM}\[span[@class='ll-label'][normalize-space(.)='Customer no.']]//input
# normalize-space(.) = all text of the tab, including the part inside <span>Loan</span>.
# normalize-space(text()) looks only at the first direct text node (" details"), so it finds 0 tabs.
${TAB_BY_NAME}                      xpath://div[@role='tab'][normalize-space(.)='{name}']
${TAB_PANEL}                        xpath://div[@role='tabpanel']
# Aim at the title itself. A predicate with .// on the <li> also matches every ANCESTOR <li> whose subtree
# holds that title, and the first of those is the parent menu: clicking it collapses the parent.
${MENU_TITLE_BY_NAME}               xpath://div[contains(@class,'ll-sub-title')][normalize-space(.)='{name}']
${MENU_LEAF_BY_NAME}                xpath://li[contains(@class,'ll-leaf')][normalize-space(.)='{name}']
# Row = the row whose FIRST cell equals the account. contains() would also take 100-200-10 and 100-200-11.
${ACCOUNT_ROW}                      //table[contains(@class,'ll-table')]//tr[td[1][normalize-space(.)='{account}']]
${DETAILS_BUTTON_BY_ACCOUNT}        xpath:${ACCOUNT_ROW}//button[normalize-space(.)='Details']
# Column number from the header name, compared exactly: contains(.,'Status') also takes "Status changed",
# and count() over both headers' preceding siblings points one column too far.
${STATUS_CELL_BY_ACCOUNT}           xpath:${ACCOUNT_ROW}/td[count(//table[contains(@class,'ll-table')]//th[normalize-space(.)='Status']/preceding-sibling::th) + 1]
# The value is the next sibling of the label span inside the same read-only item.
${READONLY_VALUE_BY_LABEL}          xpath://div[contains(@class,'ll-readonly')]/span[@class='ll-label'][normalize-space(.)='{label}']/following-sibling::span[1]
# These ids are written by hand in lab.html and never change, so an id is the simplest locator here.
${RESULT}                           id:ll-result
${RERENDER_BUTTON}                  id:ll-rerender
${OPEN_DIALOG_BUTTON}               id:ll-open-dialog
${CLOSE_DIALOG_BUTTON}              id:ll-dialog-close

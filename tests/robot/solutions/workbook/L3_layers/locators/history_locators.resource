*** Settings ***
Documentation       Layer: locators — LoanLab Payment History (/loanlab/history?loanId=<id>). Data only.
...                 Added for Workbook 3.8 from the intake form (intake/payment-history.md). Every element
...                 below has a data-testid, so no XPath and no text-based locator was needed.


*** Variables ***
${HISTORY_TITLE}            css:[data-testid="page-title"]
# Shown after the first load has finished — the screen's only "ready" signal (intake form, section 4)
${HISTORY_LOAN_NO}          css:[data-testid="loan-no"]
${HISTORY_OUTSTANDING}      css:[data-testid="outstanding"]
${HISTORY_LOAD_ERROR}       css:[data-testid="load-error"]
${HISTORY_TYPE_FILTER}      css:[data-testid="type-filter"]
${HISTORY_STATUS_FILTER}    css:[data-testid="status-filter"]
${HISTORY_EMPTY}            css:[data-testid="no-transactions"]
${HISTORY_ROWS}             css:[data-testid="txn-row"]
# One cell of every row, e.g. {column} = txn-type → all type cells, in screen order (newest first)
${HISTORY_COLUMN}           css:[data-testid="txn-row"] [data-testid="{column}"]
# A single row by its reference — the reference is unique, the row position is not
${HISTORY_ROW_BY_REF}       xpath://tr[@data-testid="txn-row"][td[@data-testid="txn-ref"][normalize-space(.)="{ref}"]]

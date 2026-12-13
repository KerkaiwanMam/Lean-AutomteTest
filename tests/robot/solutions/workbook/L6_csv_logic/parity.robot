*** Settings ***
Documentation       Workbook 6.6 — solution: parity test. Runs the LEGACY keywords and the NEW ones on the same
...                 inputs. A row passes only when both give the same status AND the same value (the same
...                 rows, or the same error message to the character). The EXPECTED column guards the test
...                 itself: two keywords that both wrongly pass would otherwise look "equal".
...                 Run from tests/robot:
...                 robot --outputdir results/ex6-6p solutions/workbook/L6_csv_logic/parity.robot
...                 run_mutations.py points LEGACY and DATA at absolute paths when it runs a copy.
Resource            ${LEGACY}
Resource            order_cases_library.resource
Test Template       Reading Gives The Same Outcome In Both
Test Tags           workbook    level6    parity


*** Variables ***
${LEGACY}       ${CURDIR}${/}..${/}..${/}..${/}exercises${/}L6_csv_logic${/}order_cases_keywords.resource
${DATA}         ${CURDIR}${/}..${/}..${/}..${/}exercises${/}L6_csv_logic${/}data
${BAD}          ${DATA}${/}bad


*** Test Cases ***                                  EXPECTED    CSV
Good file: BOM, CRLF, blank rows, quotes            PASS        ${DATA}${/}order_cases.csv
Good file without BOM                               PASS        ${DATA}${/}order_cases_no_bom.csv
File does not exist                                 FAIL        ${DATA}${/}no_such_file.csv
Header only                                         FAIL        ${BAD}${/}header_only.csv
Missing column                                      FAIL        ${BAD}${/}missing_column.csv
Blank required value                                FAIL        ${BAD}${/}blank_required.csv
Forbidden character in ID                           FAIL        ${BAD}${/}forbidden_char.csv
Several forbidden characters in ID                  FAIL        ${BAD}${/}forbidden_chars_many.csv
Duplicate ID                                        FAIL        ${BAD}${/}duplicate_id.csv
Quantity 0                                          FAIL        ${BAD}${/}quantity_zero.csv
Quantity 100                                        FAIL        ${BAD}${/}quantity_100.csv
Quantity 1.5                                        FAIL        ${BAD}${/}quantity_decimal.csv
Blank row before the error (line number quirk)      FAIL        ${BAD}${/}blank_row_before_error.csv

Selection Is The Same In Both
    [Template]    Selecting Gives The Same Outcome In Both
    PASS    ${EMPTY}
    PASS    TC-04; TC-01;
    PASS    ${SPACE}TC-02${SPACE};;
    FAIL    TC-01;TC-9
    FAIL    tc-01


*** Keywords ***
Reading Gives The Same Outcome In Both
    [Arguments]    ${expected}    ${csv}
    ${legacy}=    Outcome Of    order_cases_keywords.Read Order Cases From CSV    ${csv}
    ${new}=    Outcome Of    order_cases_library.Read Order Cases From CSV    ${csv}
    Should Be Equal    ${legacy}[0]    ${expected}    The LEGACY keyword itself did not ${expected}: ${legacy}[1]
    Should Be Equal    ${new}    ${legacy}    New and legacy differ    values=True

Selecting Gives The Same Outcome In Both
    [Arguments]    ${expected}    ${ids}
    ${cases}=    order_cases_keywords.Read Order Cases From CSV    ${DATA}${/}order_cases.csv
    ${legacy}=    Outcome Of    order_cases_keywords.Select Order Cases    ${cases}    ${ids}
    ${new}=    Outcome Of    order_cases_library.Select Order Cases    ${cases}    ${ids}
    Should Be Equal    ${legacy}[0]    ${expected}    The LEGACY keyword itself did not ${expected}: ${legacy}[1]
    Should Be Equal    ${new}    ${legacy}    New and legacy differ    values=True

Outcome Of
    [Documentation]    (status, value) — value is the return value on PASS and the error message on FAIL.
    [Arguments]    ${keyword}    @{args}
    ${status}    ${value}=    Run Keyword And Ignore Error    ${keyword}    @{args}
    RETURN    ${{ [$status, $value] }}

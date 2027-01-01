*** Settings ***
Documentation       ⚠️ SPOILER (instructor key; this repository is public) — reference solution for Lab 11.5.
...                 The product export is checked with standard libraries only.
...
...                 Run (ShopLab running), from tests/robot:
...                     robot --outputdir results/lab11-5 solutions/08_export_api.robot
Resource            ../resources/api/shoplab_api.resource
Library             String
Library             OperatingSystem
Suite Setup         Download Product Export
Test Tags           api    export


*** Test Cases ***
Header Is Exactly What The Importer Expects
    ${header}=    Get Line    ${CSV}    0
    Should Be Equal    ${header}    sku,name,name_th,category,price,stock,active

No Sku Appears Twice
    List Should Not Contain Duplicates    ${FILE_SKUS}

Export Holds The Same Products As The Catalogue
    ${api_skus}=    Get Every Sku From Api
    Lists Should Be Equal    ${FILE_SKUS}    ${api_skus}    ignore_order=True


*** Keywords ***
Download Product Export
    Login Via API    ${ADMIN}    alias=admin
    ${resp}=    GET On Session    admin    /api/admin/products/export.csv    expected_status=200
    ${file}=    Join Path    ${OUTPUT_DIR}    evidence    products.csv
    Create File    ${file}    ${resp.content.decode('utf-8')}
    ${text}=    Get File    ${file}    encoding=UTF-8-SIG
    VAR    ${CSV}    ${text}    scope=SUITE
    @{lines}=    Split To Lines    ${text}    1
    VAR    @{skus}
    FOR    ${line}    IN    @{lines}
        # The SKU is the first column and never contains a comma, so a plain split is safe HERE.
        # For other columns use a CSV parser: product names may contain commas.
        ${sku}=    Fetch From Left    ${line}    ,
        Append To List    ${skus}    ${sku}
    END
    VAR    @{FILE_SKUS}    @{skus}    scope=SUITE

Get Every Sku From Api
    Create ShopLab Session
    VAR    @{skus}
    VAR    ${page}    ${1}
    WHILE    True    limit=20
        ${params}=    Create Dictionary    page=${page}    pageSize=50
        ${resp}=    GET On Session    shoplab    /api/products    params=${params}    expected_status=200
        FOR    ${item}    IN    @{resp.json()}[items]
            Append To List    ${skus}    ${item}[sku]
        END
        IF    ${page} >= ${resp.json()}[totalPages]    BREAK
        VAR    ${page}    ${page + 1}
    END
    RETURN    ${skus}

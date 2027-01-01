*** Settings ***
Documentation       Contract checks (Module 13 §8): loads GET /api/openapi.json once per suite and
...                 compares responses with the schemas in it.
Resource            shoplab_api.resource
Library             ../../libraries/ContractLibrary.py


*** Keywords ***
Load ShopLab Contract
    [Documentation]    Use as Suite Setup. The contract comes from the running application, not from a copied
    ...    file, so the tests always compare with what this build promises.
    Create ShopLab Session    contract
    ${resp}=    GET On Session    contract    /api/openapi.json    expected_status=200
    Use Api Contract    ${resp.json()}

Response Should Match Schema
    [Arguments]    ${response}    ${schema}
    Json Should Match Schema    ${response.json()}    ${schema}

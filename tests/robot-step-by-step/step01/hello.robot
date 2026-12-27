*** Test Cases ***
Text Should Match
    Log    สวัสดี Robot Framework
    Should Be Equal    ShopLab    ShopLab

Numbers Should Match
    Should Be Equal As Numbers    2    2.0

Text Should Contain A Word
    Should Contain    Welcome to ShopLab    ShopLab

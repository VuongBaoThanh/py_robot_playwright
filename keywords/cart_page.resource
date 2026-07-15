*** Settings ***
Library     Browser
Library     Collections
Resource    ${CURDIR}/../resources/locator.resource
Resource    ${CURDIR}/../resources/variable.robot

*** Keywords ***
Verify Cart Page Load
    Get Url    equal    ${url_view_cart}
    Wait For Elements State    ${SHOPING_CART}    visible

Get All Products Name In Cart
    ${product_elements} =    Get Elements    ${TXT_CART_ITEM_NAMES}
    ${product_names}=    Create List
    FOR    ${element}    IN    @{product_elements}
        ${name}=    Get Text    ${element}
        Append To List    ${product_names}    ${name}
    END
    RETURN    ${product_names}
    
Verify Product Name In Cart
    [Arguments]     ${expected_name}
    ${names}=       Get All Products Name In Cart
    Should Contain    ${names}    ${expected_name}

Verify Product Quantity in Cart By Name
    [Arguments]     ${product_name}    ${expected_quantity}
    ${quantities}=    Get Text    ${BTN_QUANTITY_ITEM.format(productName="${product_name}")}
    Should Be Equal As Integers   ${quantities}     ${expected_quantity}

Delete Product By Name
    [Arguments]     ${product_name}
    Click    ${BTN_DELETE_ITEM.format(productName="${product_name}")}
    Wait For Elements State    ${BTN_CART_NAME.format(productName="${product_name}")}    detached

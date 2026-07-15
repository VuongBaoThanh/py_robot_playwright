*** Settings ***
Library     Browser
Library     Collections
Resource    ${CURDIR}/../resources/locator.resource
Resource    ${CURDIR}/../resources/variable.robot

*** Keywords ***
Click Products And Verify Product Page Load
    Click       ${BTN_PRODUCT}
    Get Url     equal    ${url_product}
    Wait For Elements State    ${TXT_ALL_PRODUCTS}    visible

Add To Cart By Product Name
    [Arguments]     ${product_name}
    Hover       ${BTN_PRODUCT_CARD.format(productName="${product_name}")}
    Wait For Elements State    ${BTN_ADD_TO_CART_OVERLAY.format(productName="${product_name}")}    stable
    Click       ${BTN_ADD_TO_CART_OVERLAY.format(productName="${product_name}")}


Click To Continue Shopping 
    Wait For Elements State    ${BTN_CONTINUE_SHOPPING}    visible
    Click        ${BTN_CONTINUE_SHOPPING}

Click To View Cart
    Wait For Elements State    ${BTN_VIEW_CART}    visible
    Click        ${BTN_VIEW_CART}

Search Product Name
    [Arguments]    ${keyword}
    Fill Text    ${TXT_SEARCH_PRODUCT}    ${keyword}
    Click        ${BTN_SEARCH_PRODUCT}

Verify Search Result Has Products
    [Arguments]    ${keyword}
    Wait For Elements State    ${TITLE_SEARCHED_PRODUCTS}    visible
    # Verify có kết quả trả về
    ${name_elements}=    Get Elements    ${TXT_PRODUCT_NAME_LIST}
    ${count}=    Get Length    ${name_elements}
    Should Be True    ${count} > 0    No products found for: ${keyword}

    FOR    ${name_element}    IN    @{name_elements}
        ${name}=    Get Text    ${name_element}
        Should Contain    ${name}    ${keyword}    ignore_case=True
    END

Verify Search Result Is Empty
    [Arguments]    ${keyword}
    Wait For Elements State    ${TITLE_SEARCHED_PRODUCTS}    visible
    ${name_elements}=    Get Elements    ${TXT_PRODUCT_NAME_LIST}
    ${count}=    Get Length    ${name_elements}
    Should Be True    ${count} == 0

    
    
    
    

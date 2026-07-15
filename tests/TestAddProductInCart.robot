*** Settings ***
Library     Browser
Resource    ${CURDIR}/../keywords/login_page.resource
Resource    ${CURDIR}/../keywords/home_page.resource
Resource    ${CURDIR}/../keywords/product_page.resource
Resource    ${CURDIR}/../keywords/cart_page.resource
Resource    ${CURDIR}/../keywords/common.resource
# Resource    ${CURDIR}/../resources/variable.robot
Test Setup      Setup Application    ${email}    ${username}    ${password}
Test Teardown   Teardown Application

*** Variables ***
${username}     thanhvb
${email}        thanhvb123@gmail.com
${password}     thanh


*** Test Cases ***
Add Products In Cart
    [Tags]    add_product
    Open Application    ${url_login}
    Verify Login Page Loaded
    Fill Login Info On Login Form   thanhvb123@gmail.com    thanh   
    Verify Home Page Load           ${url_home}        thanhvb
    
    Click Products And Verify Product Page Load
    Add To Cart By Product Name     Blue Top
    Click To Continue Shopping
    Add To Cart By Product Name     Stylish Dress
    Click To View Cart
    
    Verify Cart Page Load
    Verify Product Name In Cart     Blue Top
    Verify Product Name In Cart     Stylish Dress
    Delete Product By Name          Blue Top
    
Add One product to cart multiple times
    [Tags]    add_multiple_times
    Open Application    ${url_login}
    Verify Login Page Loaded
    Fill Login Info On Login Form   thanhvb123@gmail.com    thanh   
    Verify Home Page Load           ${url_home}        thanhvb
    
    Click Products And Verify Product Page Load
    Add To Cart By Product Name     Blue Top
    Click To Continue Shopping
    Add To Cart By Product Name     Blue Top
    Click To View Cart
    
    Verify Cart Page Load
    Verify Product Name In Cart     Blue Top
    Verify Product Quantity in Cart By Name    Blue Top    2
    Delete Product By Name          Blue Top

Search Product By Name Successfully
    [Tags]    search    happy_path
    Click Products And Verify Product Page Load
    Search Product Name     Blue
    Verify Search Result Has Products    Blue

Search Product With No Result
    [Tags]    search    negative
    Click Products And Verify Product Page Load
    Search Product Name     nothing
    Verify Search Result Is Empty    nothing

    
    


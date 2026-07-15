*** Settings ***
Library    Browser
Resource    ${CURDIR}/../keywords/home_page.resource

*** Keywords ***
Open Application
    [Arguments]        ${URL}   
    ## case 1 
    # Open Browser    ${URL}    browser=chromium    headless=False 
    ## case 2
    New Browser     browser=chromium    headless=False
    New Context
    New Page        ${URL}

Setup Application
    [Arguments]        ${email}    ${username}    ${password}  
    Open Application    ${url_login}
    Verify Login Page Loaded
    Fill Login Info On Login Form   ${email}    ${password}   
    Verify Home Page Load           ${url_home}        ${username}

Teardown Application
    Logout User successfully
    Close Browser
    
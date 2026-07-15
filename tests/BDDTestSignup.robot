*** Settings ***
Resource    ${CURDIR}/../keywords/signup_page.resource
Resource    ${CURDIR}/../keywords/common.resource
# Resource    ${CURDIR}/../resources/variable.robot
Test Template    

*** Variables ***


*** Keywords ***
The user opens login page 
    Open Application    ${url_login}  
    Verify Login Page Loaded

The user fills on new user signup form with ${user_name} and ${email}
    Fill Signup Form On Login Page    ${user_name}    ${email}

The user sees the Signup Page
    Verify Redirected To Signup Page    ${url_signup}

*** Test Cases ***
Register New User
    [Tags]    happy_register
    Given The user opens login page
    When The user fills on new user signup form with user_name and email
    

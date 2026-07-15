*** Settings ***
Library     Browser
Resource    ${CURDIR}/../resources/locator.resource
Resource    ${CURDIR}/../resources/variable.robot

*** Keywords ***
Verify Login Page Loaded
    Get Url    equal    ${url_login}
    Wait For Elements State    ${LOGIN_FORM}    visible
    Wait For Elements State    ${SIGNUP_FORM}   visible
    
Fill Signup Form On Login Page 
    [Arguments]      ${username}    ${email}
    Fill Text        ${SIGNUP_NAME}     ${username}
    Fill Text        ${SIGNUP_EMAIL}    ${email}
    Click            ${BTN_SIGNUP}

Not Fill Name On New User Signup Login Page
    [Arguments]      ${email}
    Fill Text        ${SIGNUP_EMAIL}    ${email}
    Click            ${BTN_SIGNUP}

Verify Name Message On New User Signup Login Page 
    [Arguments]      ${expected_msg}
    ${actual_msg}=   Get Property       ${SIGNUP_NAME}    validationMessage
    Should Be Equal  ${expected_msg}    ${actual_msg}

Not Fill Email On New User Signup Login Page
    [Arguments]      ${name}
    Fill Text        ${SIGNUP_NAME}    ${name}
    Click            ${BTN_SIGNUP}

Verify Email Message On New User Signup Login Page 
    [Arguments]      ${expected_msg}
    ${actual_msg}=      Get Property        ${SIGNUP_EMAIL}    validationMessage
    Should Contain     ${actual_msg}        ${expected_msg}     

Verify Error Message On New User Signup
    [Arguments]      ${expected_msg}
    ${actual_msg}=      Get Text    ${ERROR_MESSAGE}
    Should Contain     ${actual_msg}        ${expected_msg}  

Fill Login Info On Login Form
    [Arguments]     ${email}    ${pass}
    Fill Text    ${TXT_LOGIN_EMAIL}     ${email}
    Fill Text    ${TXT_LOGIN_PASS}      ${pass}
    Click        ${BTN_LOGIN}





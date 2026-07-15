*** Settings ***
Library    Browser

*** Variables ***
## Locator:
## https://automationexercise.com/login
${SIGNUP_NAME}      input[data-qa='signup-name']
${SIGNUP_EMAIL}     input[data-qa='signup-email']
${BTN_SIGNUP}       button[data-qa='signup-button']
${ERROR_MESSAGE}    form[action='/signup'] p    ## //form[@action='/signup']//p[text()='Email Address already exist!']
${LOGIN_FORM}       css=div.login-form
${SIGNUP_FORM}      css=div.signup-form
${TXT_LOGIN_EMAIL}  css=input[data-qa='login-email']
${TXT_LOGIN_PASS}   css=input[data-qa='login-password']
${BTN_LOGIN}        css=button[data-qa='login-button']

## https://automationexercise.com/signup
${RAD_TITLE}        css=input[value='{title}']    ## Mrs/Mr
${TXT_NAME}         xpath=//label[contains(text(),'Name')]/following-sibling::input
${TXT_EMAIL}        css=input[data-qa='email'][required]
${TXT_PASS}         css=input[data-qa='password']
${SEL_DAYS}         xpath=//select[@name='days']/option[@value='16']    ## 1,...16...31
${SEL_MONTHS}       xpath=//select[@name='months']/option[@value='12']    ## 1=January,...12= decmeber
${SEL_YEARS}        xpath=//select[@name='years']/option[@value='2021']   ## 1900,...2021
${CHECKBOX_SIGN_OUT}    xpath=//label[contains(text(),'Sign up for')]/preceding-sibling::div//input[@id='newsletter'] 
${CHK_RECEIVE}      xpath=//label[contains(text(),'Receive special')]/preceding-sibling::div//input
${TXT_FIRST_NAME}   css=input[name='first_name']
${TXT_LAST_NAME}    css=input[name='last_name']
${TXT_COMPANY}      css=input[name='company']
${TXT_ADDRESS1}     css=input[name='address1']
${SEL_COUNTRY}      css=select[name='country']     ##Singapore/India/Canada
${TXT_STATE}        css=input[name='state']
${TXT_CITY}         css=input[name='city']
${TXT_ZIPCODE}      css=input[name='zipcode']
${TXT_PHONE}        css=input[name='mobile_number']
${BTN_CREATE_ACC}   css=button[data-qa='create-account']

##Creat Account page
${TXT_CREATE_ACC}       xpath=//h2[@data-qa='account-created']/b[contains(text(),'Account Created!')]

##Delete Account page
${TXT_DELETE_ACC}       xpath=//h2[@data-qa='account-deleted']/b[contains(text(),'Account Deleted!')]

##Home page
${BTN_LOGOUT}               xpath=//a[contains(text(),'Logout')]
${TXT_USER_INFO}            xpath=//a[contains(text(),'Logged in as')]/b


## LOGIN PAGE
${url_login}            https://automationexercise.com/login
${url_signup}           https://automationexercise.com/signup
${url_home}             https://automationexercise.com/
${title}                Mrs
${country}              Canada

## account existed: user/pass/gmail
## thanhvb/thanh/thanhvb123@gmail.com

*** Test Cases ***
## Signup Page
Register user successfully
    [Tags]    register    happy_path
    Open Application      ${url_login}
    Verify Login Page Loaded
    Fill Signup Form On Login Page      thanhvb    thanhvb123@gmail.com
    Verify Redirected To Signup Page   ${url_signup}
    Verify Prefilled Data    thanhvb    thanhvb123@gmail.com

    Fill Signup Account Detail      thanh
    ...                             Thanh
    ...                             Duong
    ...                             12 Vo Thi Sau
    ...                             ${country}
    ...                             HCM
    ...                             HCM
    ...                             7000
    ...                             0934155398
    Submit Create Account
    
    Verify Account Created
    Close Browser

Validate Message Signup Page When Required Fields Empty
    [Tags]    register    validation
    Open Application      ${url_login}
    Verify Login Page Loaded
    Fill Signup Form On Login Page      thanhvb    thanhvb123@gmail.com
    Verify Redirected To Signup Page    ${url_signup}
    Submit Create Account
    Verify Required Field Validation

### Login Page
Validate Message New Signup Form When Empty Name
    [Tags]    register    name_validate
    Open Application    ${url_login}
    Verify Login Page Loaded
    Not Fill Name On New User Signup Login Page    test@gmail.com
    Verify Name Message On New User Signup Login Page     Please fill out this field.

Validate Message New Signup Form When Empty Email
    [Tags]    register    email_validate
    Open Application    ${url_login}
    Verify Login Page Loaded
    Not Fill Email On New User Signup Login Page    test
    Verify Email Message On New User Signup Login Page     Please fill out this field.

Validate Message New Signup Form When Missing @ On Email
    [Tags]    register    email_specific_char
    Open Application    ${url_login}
    Verify Login Page Loaded
    Fill Signup Form On Login Page    test    test
    Verify Email Message On New User Signup Login Page     Please include an '@' in the email address.

Validate Message When Email Missing Domain
    [Tags]    register    email_domain
    Open Application    ${url_login}
    Verify Login Page Loaded
    Fill Signup Form On Login Page    test    test@
    Verify Email Message On New User Signup Login Page    Please enter a part following '@'

Validate Message When Email Missing Local Part
    [Tags]    register    email_local_part
    Open Application    ${url_login}
    Verify Login Page Loaded
    Fill Signup Form On Login Page    test    @gmail
    Verify Email Message On New User Signup Login Page     Please enter a part followed by '@'

Validate Message When Email Has Space
    [Tags]    register    email_space
    Open Application    ${url_login}
    Verify Login Page Loaded
    Fill Signup Form On Login Page    test    test @gmail
    Verify Email Message On New User Signup Login Page     A part followed by should not contain the symbol ' '

Validate Error Message When Email Already exist
    [Tags]    register    email_existed
    Open Application    ${url_login}
    Verify Login Page Loaded
    Fill Signup Form On Login Page    test      test@gmail
    Verify Error Message On New User Signup     Email Address already exist

Login To User Account Successfully
    [Tags]    login    success
    Open Application    ${url_login}
    Verify Login Page Loaded
    Fill Login Info On Login Form   thanhvb123@gmail.com    thanh    
    Verify User Login Successfully  ${url_home}        thanhvb
    
*** Keywords ***
Open Application
    [Arguments]        ${URL}   
    ## case 1 
    # Open Browser    ${URL}    browser=chromium    headless=False 
    ## case 2
    New Browser     browser=chromium    headless=False
    New Context
    New Page        ${URL}

## Login Page
Verify Login Page Loaded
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

Verify User Login Successfully
    [Arguments]    ${home_url}    ${expected_username}
    Get Url    equal    ${home_url}
    Wait For Elements State    ${BTN_LOGOUT}    visible
    ${actual_username}=   Get Property   ${TXT_USER_INFO}    innerText
    Should Be Equal     ${actual_username}     ${expected_username}

## Signup Page
Verify Redirected To Signup Page
    [Arguments]     ${signup_url}
    Get Url     equal    ${signup_url}

Verify Prefilled Data
    [Arguments]    ${expected_name}    ${expected_email}
    ${name}=    Get Property   ${TXT_NAME}     value
    ${email}=   Get Property   ${TXT_EMAIL}    value
    Should Be Equal     ${name}     ${expected_name}
    Should Be Equal     ${email}    ${expected_email}

Fill Signup Account Detail
    [Arguments]    ${pass}
    ...            ${first_name}
    ...            ${last_name}
    ...            ${address}
    ...            ${country}
    ...            ${state}
    ...            ${city}
    ...            ${zipcode}
    ...            ${phone}

    Click       ${RAD_TITLE.format(title="Mrs")}
    Fill Text   ${TXT_PASS}         ${pass}
    Fill Text   ${TXT_FIRST_NAME}   ${first_name}
    Fill Text   ${TXT_LAST_NAME}    ${last_name}
    Fill Text   ${TXT_ADDRESS1}     ${address}
    Select Options By   ${SEL_COUNTRY}      value    ${country}
    Fill Text   ${TXT_STATE}        ${state}
    Fill Text   ${TXT_CITY}         ${city}
    Fill Text   ${TXT_ZIPCODE}      ${zipcode}
    Fill Text   ${TXT_PHONE}        ${phone}

Submit Create Account
    Click    ${BTN_CREATE_ACC}

Verify Account Created
    Wait For Elements State    ${TXT_CREATE_ACC}    visible

Verify Required Field Validation
    ${msg}=    Get Property    ${TXT_PASS}    validationMessage
    Should Not Be Empty    ${msg}
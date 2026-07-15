*** Settings ***
Library     Browser
Resource    ${CURDIR}/../keywords/login_page.resource
Resource    ${CURDIR}/../keywords/home_page.resource
Resource    ${CURDIR}/../keywords/common.resource
# Resource    ${CURDIR}/../resources/variable.robot
Test Teardown    Teardown Application

*** Variables ***


*** Test Cases ***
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
    Verify Home Page Load           ${url_home}        thanhvb
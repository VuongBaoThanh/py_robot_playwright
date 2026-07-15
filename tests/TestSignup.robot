*** Settings ***
Library     Browser
Resource    ${CURDIR}/../keywords/signup_page.resource
Resource    ${CURDIR}/../keywords/login_page.resource
Resource    ${CURDIR}/../keywords/common.resource
Resource    ${CURDIR}/../resources/variable.robot
Test Teardown    Teardown Application

*** Variables ***
${title}                Mrs
${country}              Canada

*** Test Cases ***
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
    Fill Signup Form On Login Page      tiny    tiny123@gmail.com
    Verify Redirected To Signup Page    ${url_signup}
    Submit Create Account
    Verify Required Field Validation
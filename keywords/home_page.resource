*** Settings ***
Library     Browser
Resource    ${CURDIR}/../resources/locator.resource
Resource    ${CURDIR}/../resources/variable.robot
Resource    ${CURDIR}/../keywords/login_page.resource

*** Keywords ***
Verify Home Page Load
    [Arguments]    ${home_url}    ${expected_username}
    Get Url    equal        ${home_url}
    Wait For Elements State     ${BTN_LOGOUT}   visible
    ${actual_username}=     Get Property   ${TXT_USER_INFO}    innerText
    Should Be Equal         ${actual_username}  ${expected_username}

Click Delete Account
    Click    ${BTN_DELETE_ACC}

Logout User successfully
    Click    ${BTN_LOGOUT}
    Verify Login Page Loaded

Delete User successfully
    Click    ${BTN_DELETE_ACC}
    Get Url    equal    ${url_delete_acc}
    Get Property    ${TXT_DELETE_ACC}    visible
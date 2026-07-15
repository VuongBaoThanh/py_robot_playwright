*** Settings ***
Library     Browser
Resource    ${CURDIR}/../resources/locator.resource

*** Keywords ***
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

*** Variables ***
## Login Page
${SIGNUP_NAME}          input[data-qa='signup-name']
${SIGNUP_EMAIL}         input[data-qa='signup-email']
${BTN_SIGNUP}           button[data-qa='signup-button']
${ERROR_MESSAGE}        form[action='/signup'] p    ## //form[@action='/signup']//p[text()='Email Address already exist!']
${LOGIN_FORM}           css=div.login-form
${SIGNUP_FORM}          css=div.signup-form
${TXT_LOGIN_EMAIL}      css=input[data-qa='login-email']
${TXT_LOGIN_PASS}       css=input[data-qa='login-password']
${BTN_LOGIN}            css=button[data-qa='login-button']

## Signup Page
${RAD_TITLE}            css=input[value='{title}']    ## Mrs/Mr
${TXT_NAME}             xpath=//label[contains(text(),'Name')]/following-sibling::input
${TXT_EMAIL}            css=input[data-qa='email'][required]
${TXT_PASS}             css=input[data-qa='password']
${SEL_DAYS}             xpath=//select[@name='days']/option[@value='16']    ## 1,...16...31
${SEL_MONTHS}           xpath=//select[@name='months']/option[@value='12']    ## 1=January,...12= decmeber
${SEL_YEARS}            xpath=//select[@name='years']/option[@value='2021']   ## 1900,...2021
${CHECKBOX_SIGN_OUT}    xpath=//label[contains(text(),'Sign up for')]/preceding-sibling::div//input[@id='newsletter'] 
${CHK_RECEIVE}          xpath=//label[contains(text(),'Receive special')]/preceding-sibling::div//input
${TXT_FIRST_NAME}       css=input[name='first_name']
${TXT_LAST_NAME}        css=input[name='last_name']
${TXT_COMPANY}          css=input[name='company']
${TXT_ADDRESS1}         css=input[name='address1']
${SEL_COUNTRY}          css=select[name='country']     ##Singapore/India/Canada
${TXT_STATE}            css=input[name='state']
${TXT_CITY}             css=input[name='city']
${TXT_ZIPCODE}          css=input[name='zipcode']
${TXT_PHONE}            css=input[name='mobile_number']
${BTN_CREATE_ACC}       css=button[data-qa='create-account']

##Creat Account page
${TXT_CREATE_ACC}       xpath=//h2[@data-qa='account-created']/b[contains(text(),'Account Created!')]

##Delete Account page
${TXT_DELETE_ACC}       xpath=//h2[@data-qa='account-deleted']/b[contains(text(),'Account Deleted!')]

##Home page
${BTN_LOGOUT}           xpath=//a[contains(text(),'Logout')]
${TXT_USER_INFO}        xpath=//a[contains(text(),'Logged in as')]/b
${BTN_DELETE_ACC}       xpath=//a[contains(text(),'Delete Account')]
${BTN_PRODUCT}          xpath=//i[@class='material-icons card_travel']/parent::a[contains(text(),'Products')]
${BTN_CART}             xpath=//i[@class='fa fa-shopping-cart']/parent::a[contains(text(),'Cart')]

## Common
${BTN_PRODUCT_CARD}          xpath=//div[@class='productinfo text-center'][.//p[contains(text(),'{productName}')]]
${BTN_ADD_TO_CART_OVERLAY}  xpath=//div[@class='overlay-content']//p[contains(text(),'{productName}')]/following-sibling::a[contains(text(),'Add to cart')]


##Add to cart
${BTN_VIEW_CART}        xpath=//div[@class='modal-content']//p//u[contains(text(),'View Cart')]
${BTN_CONTINUE_SHOPPING}    xpath=//button[contains(text(),'Continue Shopping')]
${SHOPING_CART}         xpath=//div[@class='breadcrumbs']//ol//li[text()='Shopping Cart']

## Product Page
${TXT_ALL_PRODUCTS}     xpath=//h2[contains(@class,'title')][text()='All Products']
${TXT_SEARCH_PRODUCT}   css=input#search_product
${BTN_SEARCH_PRODUCT}   css=button#submit_search
${TXT_PRODUCT_NAME_LIST}    xpath=//div[@class='productinfo text-center']//p
${TITLE_SEARCHED_PRODUCTS}  xpath=//h2[@class='title text-center'][contains(text(), 'Searched Products')]

## Cart Pages
${TXT_CART_ITEM_NAMES}  css=td[class='cart_description'] h4 a
${BTN_CART_NAME}        xpath=//td[@class='cart_description']//a[contains(text(),'{productName}')]
${BTN_QUANTITY_ITEM}    xpath=//a[contains(text(),'{productName}')]/ancestor::tr//td[@class='cart_quantity']/button
${BTN_DELETE_ITEM}      xpath=//a[contains(text(),'{productName}')]/ancestor::tr//td[@class='cart_delete']//a

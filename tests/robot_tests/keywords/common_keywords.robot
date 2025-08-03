common_keywords_robot = """*** Settings ***
Documentation    Common keywords for web automation
Library          SeleniumLibrary
Variables        ../../../config/config.py

*** Keywords ***
Open Browser To Login Page
    [Documentation]    Opens browser and navigates to login page
    Open Browser    ${BASE_URL}/login    ${BROWSER}
    Maximize Browser Window
    Set Selenium Implicit Wait    ${IMPLICIT_WAIT}

Close Browser Session
    [Documentation]    Closes the browser session
    Close Browser

Login With Credentials
    [Documentation]    Login with provided credentials
    [Arguments]    ${username}    ${password}
    Input Text    id=username    ${username}
    Input Text    id=password    ${password}
    Click Button    id=login-button

Verify Login Success
    [Documentation]    Verifies successful login
    Wait Until Element Is Visible    id=logout
    Location Should Contain    /dashboard

Verify Login Failure
    [Documentation]    Verifies login failure
    Wait Until Element Is Visible    class=error-message
    Element Should Not Be Visible    id=logout

Take Screenshot On Failure
    [Documentation]    Takes screenshot when test fails
    ${timestamp}=    Get Time    epoch
    Capture Page Screenshot    failure_${timestamp}.png
login_tests_robot = """*** Settings ***
Documentation    Login functionality tests
Resource         ../keywords/common_keywords.robot
Test Setup       Open Browser To Login Page
Test Teardown    Run Keywords    Take Screenshot On Failure    AND    Close Browser Session

*** Test Cases ***
Valid Login Test
    [Documentation]    Test successful login with valid credentials
    [Tags]    smoke    login
    Login With Credentials    ${TEST_USERNAME}    ${TEST_PASSWORD}
    Verify Login Success

Invalid Username Test
    [Documentation]    Test login with invalid username
    [Tags]    negative    login
    Login With Credentials    invalid_user    ${TEST_PASSWORD}
    Verify Login Failure

Invalid Password Test
    [Documentation]    Test login with invalid password
    [Tags]    negative    login
    Login With Credentials    ${TEST_USERNAME}    invalid_pass
    Verify Login Failure

Empty Credentials Test
    [Documentation]    Test login with empty credentials
    [Tags]    negative    login
    Click Button    id=login-button
    Verify Login Failure

Multiple Login Attempts
    [Documentation]    Test multiple failed login attempts
    [Tags]    security    login
    FOR    ${i}    IN RANGE    3
        Login With Credentials    invalid_user    invalid_pass
        Verify Login Failure
        Sleep    1s
    END
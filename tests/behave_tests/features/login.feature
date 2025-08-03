login_feature = """Feature: User Login
    As a user
    I want to login to the application
    So that I can access my account

    Background:
        Given I am on the login page

    Scenario: Successful login with valid credentials
        Given I have valid login credentials
        When I enter my username and password
        And I click the login button
        Then I should be successfully logged in
        And I should see the dashboard

    Scenario: Failed login with invalid credentials
        Given I have invalid login credentials
        When I enter my username and password
        And I click the login button
        Then I should see an error message
        And I should remain on the login page

    Scenario Outline: Login with different credential combinations
        Given I have "<username>" and "<password>"
        When I enter my username and password
        And I click the login button
        Then I should see "<result>"

        Examples:
            | username    | password    | result        |
            | valid_user  | valid_pass  | dashboard     |
            | invalid_user| valid_pass  | error message |
            | valid_user  | invalid_pass| error message |
            | empty       | empty       | error message |

    Scenario: Login form validation
        Given I am on the login page
        When I click the login button without entering credentials
        Then I should see validation errors
        And the login button should remain disabled
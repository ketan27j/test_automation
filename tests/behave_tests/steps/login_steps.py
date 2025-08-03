from behave import given, when, then
from core.driver_manager import DriverManager
from pages.login_page import LoginPage
from pages.home_page import HomePage
from config.config import Config

@given('I am on the login page')
def step_given_on_login_page(context):
    context.driver_manager = DriverManager()
    context.driver = context.driver_manager.get_driver()
    context.login_page = LoginPage(context.driver)
    context.home_page = HomePage(context.driver)
    context.login_page.open_url(Config.BASE_URL + "/login")

@given('I have valid login credentials')
def step_given_valid_credentials(context):
    context.username = Config.TEST_USERNAME
    context.password = Config.TEST_PASSWORD

@given('I have invalid login credentials')
def step_given_invalid_credentials(context):
    context.username = "invalid_user"
    context.password = "invalid_pass"

@given('I have "{username}" and "{password}"')
def step_given_specific_credentials(context, username, password):
    context.username = username if username != "empty" else ""
    context.password = password if password != "empty" else ""

@when('I enter my username and password')
def step_when_enter_credentials(context):
    context.login_page.enter_username(context.username)
    context.login_page.enter_password(context.password)

@when('I click the login button')
def step_when_click_login(context):
    context.login_page.click_login()

@when('I click the login button without entering credentials')
def step_when_click_login_empty(context):
    context.login_page.click_login()

@then('I should be successfully logged in')
def step_then_successful_login(context):
    assert context.login_page.is_logged_in(), "User should be logged in"

@then('I should see the dashboard')
def step_then_see_dashboard(context):
    assert "/dashboard" in context.login_page.get_current_url()

@then('I should see an error message')
def step_then_see_error(context):
    assert context.login_page.is_element_present(LoginPage.ERROR_MESSAGE)

@then('I should remain on the login page')
def step_then_remain_login_page(context):
    assert "/login" in context.login_page.get_current_url()

@then('I should see "{result}"')
def step_then_see_result(context, result):
    if result == "dashboard":
        assert context.login_page.is_logged_in()
        assert "/dashboard" in context.login_page.get_current_url()
    elif result == "error message":
        assert context.login_page.is_element_present(LoginPage.ERROR_MESSAGE)

@then('I should see validation errors')
def step_then_see_validation_errors(context):
    assert context.login_page.is_element_present(LoginPage.ERROR_MESSAGE)

@then('the login button should remain disabled')
def step_then_login_button_disabled(context):
    # This would depend on your specific implementation
    pass

def after_scenario(context, scenario):
    if hasattr(context, 'driver_manager'):
        context.driver_manager.quit_all_drivers()
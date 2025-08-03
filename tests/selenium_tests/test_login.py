import pytest
from core.driver_manager import DriverManager
from pages.login_page import LoginPage
from pages.home_page import HomePage
from config.config import Config

class TestLogin:
    @pytest.fixture(autouse=True)
    def setup(self):
        Config.ensure_directories()
        self.driver_manager = DriverManager()
        self.driver = self.driver_manager.get_driver()
        self.login_page = LoginPage(self.driver)
        self.home_page = HomePage(self.driver)
        yield
        self.driver_manager.quit_all_drivers()
    
    def test_successful_login(self):
        # Navigate to login page
        self.login_page.open_url(Config.BASE_URL)
        
        # Perform login
        # self.login_page.login(Config.TEST_USERNAME, Config.TEST_PASSWORD)
        
        # Verify successful login
        # assert self.login_page.is_logged_in(), "User should be logged in"
        # assert Config.BASE_URL + "/dashboard" in self.login_page.get_current_url()
    
    # def test_invalid_login(self):
    #     # Navigate to login page
    #     self.login_page.open_url(Config.BASE_URL + "/login")
        
    #     # Attempt login with invalid credentials
    #     self.login_page.login("invalid_user", "invalid_pass")
        
    #     # Verify error message
    #     error_message = self.login_page.get_error_message()
    #     assert "Invalid credentials" in error_message
    #     assert not self.login_page.is_logged_in()
    
    # def test_empty_credentials(self):
    #     # Navigate to login page
    #     self.login_page.open_url(Config.BASE_URL + "/login")
        
    #     # Attempt login with empty credentials
    #     self.login_page.click_login()
        
    #     # Verify validation messages
    #     assert self.login_page.is_element_present(LoginPage.ERROR_MESSAGE)
    
    # @pytest.mark.parametrize("username,password,expected_result", [
    #     ("valid_user", "valid_pass", True),
    #     ("invalid_user", "invalid_pass", False),
    #     ("", "", False),
    # ])
    # def test_login_scenarios(self, username, password, expected_result):
    #     self.login_page.open_url(Config.BASE_URL + "/login")
    #     self.login_page.login(username, password)
        
    #     if expected_result:
    #         assert self.login_page.is_logged_in()
    #     else:
    #         assert not self.login_page.is_logged_in()
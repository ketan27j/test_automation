from selenium.webdriver.common.by import By
from core.base_page import BasePage

class LoginPage(BasePage):
    # Locators
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    LOGOUT_BUTTON = (By.ID, "logout")
    
    def enter_username(self, username):
        self.type_text(self.USERNAME_FIELD, username)
        return self
    
    def enter_password(self, password):
        self.type_text(self.PASSWORD_FIELD, password)
        return self
    
    def click_login(self):
        self.click(self.LOGIN_BUTTON)
        return self
    
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self
    
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
    
    def is_logged_in(self):
        return self.is_element_present(self.LOGOUT_BUTTON)
    
    def logout(self):
        if self.is_logged_in():
            self.click(self.LOGOUT_BUTTON)
        return self
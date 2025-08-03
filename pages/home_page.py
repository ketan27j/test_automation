from selenium.webdriver.common.by import By
from core.base_page import BasePage

class HomePage(BasePage):
    # Locators
    WELCOME_MESSAGE = (By.CLASS_NAME, "welcome-message")
    USER_PROFILE = (By.ID, "user-profile")
    NAVIGATION_MENU = (By.CLASS_NAME, "nav-menu")
    
    def get_welcome_message(self):
        return self.get_text(self.WELCOME_MESSAGE)
    
    def is_user_logged_in(self):
        return self.is_element_present(self.USER_PROFILE)
    
    def navigate_to_profile(self):
        self.click(self.USER_PROFILE)
        return self
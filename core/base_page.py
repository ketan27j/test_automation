from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
from config.config import Config
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.IMPLICIT_WAIT)
    
    def open_url(self, url):
        self.driver.get(url)
        return self
    
    def find_element(self, locator, timeout=None):
        timeout = timeout or Config.IMPLICIT_WAIT
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator, timeout=None):
        timeout = timeout or Config.IMPLICIT_WAIT
        wait = WebDriverVait(self.driver, timeout)
        wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)
    
    def click(self, locator, timeout=None):
        element = self.wait_for_clickable(locator, timeout)
        element.click()
        return self
    
    def type_text(self, locator, text, timeout=None):
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)
        return self
    
    def get_text(self, locator, timeout=None):
        element = self.find_element(locator, timeout)
        return element.text
    
    def wait_for_visible(self, locator, timeout=None):
        timeout = timeout or Config.IMPLICIT_WAIT
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_clickable(self, locator, timeout=None):
        timeout = timeout or Config.IMPLICIT_WAIT
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))
    
    def is_element_present(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        return self
    
    def hover_over_element(self, locator):
        element = self.find_element(locator)
        ActionChains(self.driver).move_to_element(element).perform()
        return self
    
    def take_screenshot(self, filename=None):
        if not filename:
            filename = f"screenshot_{int(time.time())}.png"
        
        screenshot_path = Config.SCREENSHOTS_DIR / filename
        self.driver.save_screenshot(str(screenshot_path))
        return str(screenshot_path)
    
    def get_current_url(self):
        return self.driver.current_url
    
    def get_page_title(self):
        return self.driver.title
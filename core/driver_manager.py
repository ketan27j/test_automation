from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from config.config import Config
from config.browser_config import BrowserConfig
import threading

class DriverManager:
    _instance = None
    _lock = threading.Lock()
    _drivers = {}
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance
    
    def get_driver(self, browser=None, headless=None):
        browser = browser or Config.BROWSER
        headless = headless if headless is not None else Config.HEADLESS
        
        thread_id = threading.get_ident()
        driver_key = f"{browser}_{headless}_{thread_id}"
        
        if driver_key not in self._drivers:
            self._drivers[driver_key] = self._create_driver(browser, headless)
        
        return self._drivers[driver_key]
    
    def _create_driver(self, browser, headless):
        if browser.lower() == "chrome":
            service = ChromeService(ChromeDriverManager().install())
            options = BrowserConfig.get_chrome_options(headless)
            driver = webdriver.Chrome(service=service, options=options)
        elif browser.lower() == "firefox":
            service = FirefoxService(GeckoDriverManager().install())
            options = BrowserConfig.get_firefox_options(headless)
            driver = webdriver.Firefox(service=service, options=options)
        elif browser.lower() == "edge":
            service = EdgeService(EdgeChromiumDriverManager().install())
            options = BrowserConfig.get_edge_options(headless)
            driver = webdriver.Edge(service=service, options=options)
        else:
            raise ValueError(f"Unsupported browser: {browser}")
        
        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        return driver
    
    def quit_driver(self, browser=None, headless=None):
        browser = browser or Config.BROWSER
        headless = headless if headless is not None else Config.HEADLESS
        thread_id = threading.get_ident()
        driver_key = f"{browser}_{headless}_{thread_id}"
        
        if driver_key in self._drivers:
            self._drivers[driver_key].quit()
            del self._drivers[driver_key]
    
    def quit_all_drivers(self):
        for driver in self._drivers.values():
            try:
                driver.quit()
            except:
                pass
        self._drivers.clear()
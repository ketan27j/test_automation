import os
import yaml
from pathlib import Path

class Config:
    # Project paths
    BASE_DIR = Path(__file__).parent.parent
    CONFIG_DIR = BASE_DIR / "config"
    REPORTS_DIR = BASE_DIR / "reports"
    SCREENSHOTS_DIR = BASE_DIR / "screenshots"
    
    # Test URLs
    BASE_URL = os.getenv("BASE_URL", "https://solalerter.cryptoconsulting.tech/")
    
    # Browser settings
    BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "10"))
    
    # Test data
    TEST_USERNAME = os.getenv("TEST_USERNAME", "testuser")
    TEST_PASSWORD = os.getenv("TEST_PASSWORD", "testpass")
    
    @classmethod
    def load_config(cls, config_file="test_config.yaml"):
        config_path = cls.CONFIG_DIR / config_file
        if config_path.exists():
            with open(config_path, 'r') as file:
                return yaml.safe_load(file)
        return {}
    
    @classmethod
    def ensure_directories(cls):
        cls.REPORTS_DIR.mkdir(exist_ok=True)
        cls.SCREENSHOTS_DIR.mkdir(exist_ok=True)
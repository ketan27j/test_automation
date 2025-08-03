import time
import random
import string
from datetime import datetime
from config.config import Config

class TestUtils:
    @staticmethod
    def generate_random_string(length=8):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
    @staticmethod
    def generate_random_email():
        return f"test_{TestUtils.generate_random_string()}@example.com"
    
    @staticmethod
    def wait(seconds):
        time.sleep(seconds)
    
    @staticmethod
    def get_timestamp():
        return datetime.now().strftime("%Y%m%d_%H%M%S")
    
    @staticmethod
    def log_test_step(step_description):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {step_description}")
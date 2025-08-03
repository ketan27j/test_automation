import os
import sys
import subprocess
import argparse
from pathlib import Path
from config.config import Config

class TestRunner:
    def __init__(self):
        Config.ensure_directories()
        self.base_dir = Path(__file__).parent
    
    def run_selenium_tests(self, test_file=None, markers=None):
        cmd = ["python3", "-m", "pytest", "tests/selenium_tests/"]
        
        if test_file:
            cmd.append(f"tests/selenium_tests/{test_file}")
        
        if markers:
            cmd.extend(["-m", markers])
        
        cmd.extend([
            "--html=reports/selenium_report.html",
            "--self-contained-html",
            "-v"
        ])
        
        print("Running Selenium tests...")
        return subprocess.run(cmd, cwd=self.base_dir)
    
    def run_robot_tests(self, test_suite=None, tags=None):
        cmd = ["python3", "-m", "robot"]
        
        if tags:
            cmd.extend(["--include", tags])
        
        cmd.extend([
            "--outputdir", "reports/robot",
            "--report", "robot_report.html",
            "--log", "robot_log.html"
        ])
        
        if test_suite:
            cmd.append(f"tests/robot_tests/test_suites/{test_suite}")
        else:
            cmd.append("tests/robot_tests/test_suites/")
        
        print("Running Robot Framework tests...")
        return subprocess.run(cmd, cwd=self.base_dir)
    
    def run_behave_tests(self, feature=None, tags=None):
        cmd = ["python3", "-m", "behave"]
        
        if tags:
            cmd.extend(["--tags", tags])
        
        cmd.extend([
            "--format", "html",
            "--outfile", "reports/behave_report.html",
            "--format", "pretty"
        ])
        
        if feature:
            cmd.append(f"tests/behave_tests/features/{feature}")
        else:
            cmd.append("tests/behave_tests/features/")
        
        print("Running Behave tests...")
        return subprocess.run(cmd, cwd=self.base_dir)
    
    def run_all_tests(self):
        print("Running all test suites...")
        
        # Run Selenium tests
        self.run_selenium_tests()
        
        # Run Robot Framework tests  
        self.run_robot_tests()
        
        # Run Behave tests
        self.run_behave_tests()
        
        print("All tests completed. Check reports/ directory for results.")

def main():
    parser = argparse.ArgumentParser(description="Automation Test Runner")
    parser.add_argument("--framework", choices=["selenium", "robot", "behave", "all"], 
                       default="all", help="Test framework to run")
    parser.add_argument("--test-file", help="Specific test file to run")
    parser.add_argument("--tags", help="Tags to filter tests")
    parser.add_argument("--browser", default="chrome", help="Browser to use")
    parser.add_argument("--headless", action="store_true", help="Run in headless mode")
    
    args = parser.parse_args()
    
    # Set environment variables
    os.environ["BROWSER"] = args.browser
    os.environ["HEADLESS"] = str(args.headless).lower()
    
    runner = TestRunner()
    
    if args.framework == "selenium":
        runner.run_selenium_tests(args.test_file, args.tags)
    elif args.framework == "robot":
        runner.run_robot_tests(args.test_file, args.tags)
    elif args.framework == "behave":
        runner.run_behave_tests(args.test_file, args.tags)
    else:
        runner.run_all_tests()

if __name__ == "__main__":
    main()
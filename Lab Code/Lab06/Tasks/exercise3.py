import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTestResult(unittest.TextTestResult):

    def addFailure(self, test, err):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"failure_screenshot_{timestamp}.png"

        if hasattr(test, "driver"):
            test.driver.save_screenshot(filename)
            print("\nFailure screenshot saved:", filename)

        super().addFailure(test, err)

    def addError(self, test, err):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"error_screenshot_{timestamp}.png"

        if hasattr(test, "driver"):
            test.driver.save_screenshot(filename)
            print("\nError screenshot saved:", filename)

        super().addError(test, err)

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        self.assertIn("Wrong Title", self.driver.title)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(
        ScreenshotTest
    )

    runner = unittest.TextTestRunner(
        resultclass=ScreenshotTestResult,
        verbosity=2
    )

    runner.run(suite)

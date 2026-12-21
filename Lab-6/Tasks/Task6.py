
import unittest
from selenium import webdriver
from datetime import datetime
import os

class TimestampScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

        os.makedirs("Screenshots", exist_ok=True)

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        # Test condition
        self.assertIn("Google", self.driver.title)

    def tearDown(self):

        # Check whether the test failed
        if hasattr(self, "_outcome"):
            result = self._outcome.result

            test_failed = any(
                test is self for test, error in result.failures
            )

            test_errored = any(
                test is self for test, error in result.errors
            )

            if test_failed or test_errored:

                timestamp = datetime.now().strftime(
                    "%Y%m%d_%H%M%S"
                )

                filename = (
                    f"Screenshots/failure_{timestamp}.png"
                )

                self.driver.save_screenshot(filename)

                print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()

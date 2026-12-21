
import unittest
from selenium import webdriver
import os

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        os.makedirs("Screenshots", exist_ok=True)

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")

            assert "Google" in self.driver.title

            print("Page title test passed.")

        except AssertionError:
            self.driver.save_screenshot(
                "Screenshots/failure_screenshot.png"
            )

            print("Failure screenshot saved.")
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()

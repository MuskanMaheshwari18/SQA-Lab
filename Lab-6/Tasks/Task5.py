
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

driver = webdriver.Chrome()

try:
    driver.get("https://www.python.org")

    driver.maximize_window()

    os.makedirs("Screenshots", exist_ok=True)

    # Locate website header
    header = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "touchnav-wrapper")
        )
    )

    # Capture header only
    header.screenshot("Screenshots/header_screenshot.png")

    print("Header screenshot saved successfully.")

finally:
    driver.quit()

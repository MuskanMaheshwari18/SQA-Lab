
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

driver = webdriver.Chrome()

try:
    driver.get("https://www.wikipedia.org")

    os.makedirs("Screenshots", exist_ok=True)

    # Locate Wikipedia logo
    logo = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".central-textlogo")
        )
    )

    # Capture only logo element
    logo.screenshot("Screenshots/wikipedia_logo.png")

    print("Element screenshot saved.")

finally:
    driver.quit()

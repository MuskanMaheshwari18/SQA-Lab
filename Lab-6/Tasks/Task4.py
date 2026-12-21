
from selenium import webdriver
import time
import os

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    os.makedirs("Screenshots", exist_ok=True)

    websites = {
        "Google": "https://www.google.com",
        "Wikipedia": "https://www.wikipedia.org",
        "Python": "https://www.python.org"
    }

    for name, url in websites.items():

        driver.get(url)
        time.sleep(3)

        filename = f"Screenshots/{name.lower()}_screenshot.png"

        driver.save_screenshot(filename)

        print(name, "screenshot saved successfully.")

finally:
    driver.quit()

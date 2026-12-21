
from selenium import webdriver
import time
import os

driver = webdriver.Chrome()

try:
    driver.get("https://www.wikipedia.org")

    driver.maximize_window()
    time.sleep(2)

    os.makedirs("Screenshots", exist_ok=True)

    # Save browser screenshot
    driver.save_screenshot("Screenshots/wikipedia_screenshot.png")

    print("Screenshot saved.")

    # Get screenshot as Base64
    screenshot_b64 = driver.get_screenshot_as_base64()

    # Get screenshot as PNG bytes
    screenshot_bytes = driver.get_screenshot_as_png()

    print("Base64 characters:", len(screenshot_b64))
    print("PNG bytes:", len(screenshot_bytes))

finally:
    driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    # Button 1: Enable After
    enable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    enable_button.click()
    print("Enable After button clicked successfully.")

    # Button 2: Color Change
    color_button = wait.until(
        EC.element_to_be_clickable((By.ID, "colorChange"))
    )
    color_button.click()
    print("Color Change button clicked successfully.")

    # Button 3: Visible After
    visible_button = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    visible_button.click()
    print("Visible After button clicked successfully.")

finally:
    driver.quit()

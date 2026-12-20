
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/checkbox")

time.sleep(5)

print("Page Title:", driver.title)
print("Current URL:", driver.current_url)

print("Page Content:")
print(driver.find_element(By.TAG_NAME, "body").text[:2000])

print("Checkbox exists:",
      len(driver.find_elements(By.ID, "tree-node-home")))

driver.save_screenshot("debug.png")

input("Press Enter to close browser...")
driver.quit()


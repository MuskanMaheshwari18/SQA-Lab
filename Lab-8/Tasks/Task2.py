from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

# Using ID
username1 = driver.find_element(By.ID, "user-name")
print("Username found using ID")

# Using NAME
username2 = driver.find_element(By.NAME, "user-name")
print("Username found using NAME")

# Using CSS Selector
username3 = driver.find_element(By.CSS_SELECTOR, "input#user-name")
print("Username found using CSS Selector")

driver.quit()
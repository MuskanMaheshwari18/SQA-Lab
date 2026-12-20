
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")

# Select Male
male = driver.find_element(By.ID, "gender-radio-1")
driver.find_element(
    By.XPATH, "//label[@for='gender-radio-1']"
).click()

print("Male Selected:", male.is_selected())

time.sleep(1)

# Select Female
female = driver.find_element(By.ID, "gender-radio-2")
driver.find_element(
    By.XPATH, "//label[@for='gender-radio-2']"
).click()

print("Female Selected:", female.is_selected())
print("Male Selected After:", male.is_selected())

driver.quit()
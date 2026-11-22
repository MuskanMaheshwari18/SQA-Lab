
#Exercise 1:

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()

# First Name
driver.find_element(By.ID, "firstName").send_keys("Ali")

# Last Name
driver.find_element(By.ID, "lastName").send_keys("Ahmed")

# Email
driver.find_element(By.ID, "userEmail").send_keys("ali@gmail.com")

# Gender
driver.find_element(
    By.XPATH, "//label[@for='gender-radio-1']"
).click()

# Mobile Number
driver.find_element(By.ID, "userNumber").send_keys("03001234567")

# Verify values
print("First Name:", driver.find_element(By.ID, "firstName").get_attribute("value"))
print("Last Name:", driver.find_element(By.ID, "lastName").get_attribute("value"))
print("Email:", driver.find_element(By.ID, "userEmail").get_attribute("value"))
print("Mobile:", driver.find_element(By.ID, "userNumber").get_attribute("value"))

print("Registration form filled successfully!")

time.sleep(3)
driver.quit()

#Exercise 2:

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/checkbox")

checkbox = driver.find_element(By.ID, "tree-node-home")
label = driver.find_element(
    By.XPATH, "//label[@for='tree-node-home']"
)

# Initial state
print("Initial State:", checkbox.is_selected())

# First click
label.click()
time.sleep(1)
print("After First Click:", checkbox.is_selected())

# Second click
label.click()
time.sleep(1)
print("After Second Click:", checkbox.is_selected())

driver.quit()

#Exercise 3:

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

#Exercise 4:

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_select.asp")

dropdown = driver.find_element(By.ID, "cars")
select = Select(dropdown)

# Select by visible text
select.select_by_visible_text("Volvo")
print("Selected:", select.first_selected_option.text)

# Select by index
select.select_by_index(1)
print("Selected:", select.first_selected_option.text)

# Select by value
select.select_by_value("opel")
print("Selected:", select.first_selected_option.text)

driver.quit()

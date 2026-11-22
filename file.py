#Excercise 3:
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")

links = driver.find_elements(By.TAG_NAME, "a")

print("Total links on Wikipedia:", len(links))

driver.quit()

#Excercise 4:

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

#Exercise 5:

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_forms.asp")

inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

print("Total text inputs:", len(inputs))

for item in inputs:
    print("Input ID:", item.get_attribute("id"))

driver.quit()

#Exercise 6:

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_tables.asp")

# Locate 2nd td inside 3rd tr of first table
cell = driver.find_element(
    By.XPATH, "(//table)[1]//tr[3]/td[2]"
)

print("Located Cell Text:", cell.text)

driver.quit()

#Exercise 6b:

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

#Exercise 7:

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

#Exercise 8:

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

#Exercise 9:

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

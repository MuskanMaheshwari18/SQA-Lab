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
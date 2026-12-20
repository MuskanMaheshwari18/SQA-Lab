from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")

# Store title before refresh
before_refresh = driver.title
print("Before Refresh:", before_refresh)

time.sleep(2)

driver.refresh()
time.sleep(2)

after_refresh = driver.title
print("After Refresh:", after_refresh)

if before_refresh == after_refresh:
    print("Title remained the same.")
else:
    print("Title changed.")

driver.quit()
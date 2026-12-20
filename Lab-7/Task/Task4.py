from selenium import webdriver
import time

driver = webdriver.Chrome()

# Maximize window
driver.maximize_window()

# First website
driver.get("https://www.google.com")
print("First Title:", driver.title)
print("First URL:", driver.current_url)
time.sleep(2)

# Second website
driver.get("https://www.wikipedia.org")
print("Second Title:", driver.title)
print("Second URL:", driver.current_url)
time.sleep(2)

# Back
driver.back()
time.sleep(2)
print("After Back:", driver.title)

# Forward
driver.forward()
time.sleep(2)
print("After Forward:", driver.title)

# Refresh
driver.refresh()
time.sleep(2)
print("After Refresh:", driver.title)

# Close
driver.quit()
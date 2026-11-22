#Excercise 3:
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.wikipedia.org")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.python.org")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

driver.back()
time.sleep(2)
driver.back()
print("After Back:", driver.title)

driver.forward()
time.sleep(2)
print("After Forward:", driver.title)

driver.quit()


#Excercise 4:


from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
time.sleep(2)

driver.get("https://www.wikipedia.org")
time.sleep(2)

driver.get("https://www.python.org")
time.sleep(2)

driver.back()
time.sleep(2)
driver.back()

print("After Back:", driver.title)

driver.forward()
time.sleep(2)

print("After Forward:", driver.title)

driver.quit()


#Excercise 5:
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

#Excercise 6:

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
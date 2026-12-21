
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# IMPLICIT WAIT
driver = webdriver.Chrome()

try:
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")

    start_time = time.time()

    btn = driver.find_element(By.ID, "enableAfter")

    end_time = time.time()

    implicit_time = end_time - start_time

    print("Implicit Wait Result:", btn.text)
    print("Implicit Wait Time:", round(implicit_time, 2), "seconds")

finally:
    driver.quit()


# EXPLICIT WAIT
driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    start_time = time.time()

    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    end_time = time.time()

    explicit_time = end_time - start_time

    print("Explicit Wait Result:", btn.text)
    print("Explicit Wait Time:", round(explicit_time, 2), "seconds")

finally:
    driver.quit()

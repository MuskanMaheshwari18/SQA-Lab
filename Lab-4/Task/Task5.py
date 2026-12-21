
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "confirmButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    confirm = driver.switch_to.alert

    print("Confirmation message:", confirm.text)

    # Dismiss confirmation
    confirm.dismiss()

    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "confirmResult"))
    )

    print("Result after dismissing:", result.text)

finally:
    driver.quit()

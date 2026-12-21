
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    wait = WebDriverWait(driver, 10)

    # Simple Alert
    driver.find_element(By.ID, "alertButton").click()
    wait.until(EC.alert_is_present())

    alert = driver.switch_to.alert
    print("Simple Alert:", alert.text)
    alert.accept()
    print("Simple alert accepted.")

    # Confirm Dialog
    driver.find_element(By.ID, "confirmButton").click()
    wait.until(EC.alert_is_present())

    confirm = driver.switch_to.alert
    print("Confirm Alert:", confirm.text)
    confirm.dismiss()

    print("Confirm dialog dismissed.")

    # Prompt Dialog
    driver.find_element(By.ID, "promtButton").click()
    wait.until(EC.alert_is_present())

    prompt = driver.switch_to.alert
    print("Prompt Alert:", prompt.text)

    prompt.send_keys("Muskan Maheshwari")
    prompt.accept()

    print("Prompt dialog accepted.")

finally:
    driver.quit()

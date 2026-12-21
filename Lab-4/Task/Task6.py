
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "promtButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    prompt = driver.switch_to.alert

    print("Prompt message:", prompt.text)

    name = "Muskan Maheshwari"

    prompt.send_keys(name)
    prompt.accept()

    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "promptResult"))
    )

    print("Prompt response:", result.text)

    if name in result.text:
        print("Verification successful: Name found.")
    else:
        print("Verification failed: Name not found.")

finally:
    driver.quit()

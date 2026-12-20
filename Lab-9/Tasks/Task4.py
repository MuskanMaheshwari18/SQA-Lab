
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_option")

    wait = WebDriverWait(driver, 15)

    # Switch to iframe containing the dropdown
    wait.until(
        EC.frame_to_be_available_and_switch_to_it((By.ID, "iframeResult"))
    )

    # Locate dropdown
    dropdown = wait.until(
        EC.presence_of_element_located((By.ID, "cars"))
    )

    select = Select(dropdown)

    # Select by visible text
    select.select_by_visible_text("Volvo")
    print("Selected by visible text:", select.first_selected_option.text)

    # Select by index
    select.select_by_index(1)
    print("Selected by index:", select.first_selected_option.text)

    # Select by value
    select.select_by_value("opel")
    print("Selected by value:", select.first_selected_option.text)

finally:
    driver.quit()

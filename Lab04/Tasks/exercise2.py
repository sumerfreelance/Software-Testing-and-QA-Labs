from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    driver.find_element(By.ID, "confirmButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    confirm = driver.switch_to.alert

    print("Confirm Text:", confirm.text)

    confirm.dismiss()
    print("Confirmation dismissed successfully.")

    time.sleep(2)

    result = driver.find_element(By.ID, "confirmResult")
    print("Page Result:", result.text)

finally:
    driver.quit()

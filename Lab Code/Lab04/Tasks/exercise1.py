from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    driver.find_element(By.ID, "alertButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    alert = driver.switch_to.alert

    print("Alert Text:", alert.text)

    alert.accept()
    print("Alert accepted successfully.")

    time.sleep(2)

finally:
    driver.quit()

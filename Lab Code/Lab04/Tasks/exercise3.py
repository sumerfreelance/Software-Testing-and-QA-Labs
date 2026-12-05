from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    driver.find_element(By.ID, "promtButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    prompt = driver.switch_to.alert

    print("Prompt Message:", prompt.text)

    prompt.send_keys("Umer Shah")

    prompt.accept()
    print("Prompt accepted successfully.")

    time.sleep(2)

    result = driver.find_element(By.ID, "promptResult")
    print("Prompt Response:", result.text)

finally:
    driver.quit()

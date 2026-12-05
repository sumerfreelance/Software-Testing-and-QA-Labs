from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()
time.sleep(3)

checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")

initial_state = checkbox.is_selected()
print("Initial Checkbox State:", initial_state)

driver.find_element(
    By.XPATH, "//label[@for='hobbies-checkbox-1']"
).click()
time.sleep(1)

new_state = checkbox.is_selected()
print("After First Click:", new_state)

driver.find_element(
    By.XPATH, "//label[@for='hobbies-checkbox-1']"
).click()
time.sleep(1)

final_state = checkbox.is_selected()
print("After Second Click:", final_state)
print("Returned to Original State:", initial_state == final_state)

driver.quit()

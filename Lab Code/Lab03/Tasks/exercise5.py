from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()
time.sleep(3)

gender_options = driver.find_elements(
    By.CSS_SELECTOR, "input[name='gender']"
)

print("Total Gender Options:", len(gender_options))

driver.find_element(
    By.XPATH, "//label[@for='gender-radio-1']"
).click()
time.sleep(1)

male = driver.find_element(By.ID, "gender-radio-1")
print("Male Selected:", male.is_selected())

driver.find_element(
    By.XPATH, "//label[@for='gender-radio-2']"
).click()
time.sleep(1)

female = driver.find_element(By.ID, "gender-radio-2")
print("Female Selected:", female.is_selected())

selected_count = sum(option.is_selected() for option in gender_options)
print("Total Selected Options:", selected_count)

driver.quit()

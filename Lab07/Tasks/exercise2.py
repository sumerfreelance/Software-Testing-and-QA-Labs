from selenium import webdriver
from selenium.webdriver.common.by import By
import re
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    time.sleep(2)

    phone = driver.find_element(By.ID, "userNumber")

    phone.clear()
    phone.send_keys("ABC1234567")

    entered_value = phone.get_attribute("value")

    print("Entered Phone Number:", entered_value)

    if re.search(r"[A-Za-z]", entered_value):
        print("FAIL: Alphabetical characters are accepted.")
    else:
        print("PASS: Alphabetical characters are not accepted.")

    if entered_value.isdigit():
        print("Phone number contains digits only.")
    else:
        print("Phone number contains invalid characters.")

    time.sleep(2)

finally:
    driver.quit()

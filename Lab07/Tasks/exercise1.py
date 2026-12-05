from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    wait = WebDriverWait(driver, 15)
    submit_btn = wait.until(
        EC.presence_of_element_located((By.ID, "submit"))
    )

    driver.execute_script("arguments[0].click();", submit_btn)

    time.sleep(2)

    required_fields = ["firstName", "lastName", "userNumber"]

    print("----- Required Field Validation -----")

    for field_id in required_fields:
        field = driver.find_element(By.ID, field_id)

        validation = driver.execute_script("""
            return {
                required: arguments[0].required,
                valid: arguments[0].validity.valid,
                message: arguments[0].validationMessage
            };
        """, field)

        print("\nField:", field_id)
        print("Required:", validation["required"])
        print("Valid:", validation["valid"])
        print("Validation Message:", validation["message"])

    first_name = driver.find_element(By.ID, "firstName")
    is_invalid = driver.execute_script(
        "return !arguments[0].validity.valid;", first_name
    )

    if is_invalid:
        print("\nPASS: Required field validation is working.")
    else:
        print("\nFAIL: First name validation was not triggered.")

finally:
    driver.quit()

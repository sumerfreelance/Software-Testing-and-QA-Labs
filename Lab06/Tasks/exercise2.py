from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://www.selenium.dev/")
    driver.maximize_window()

    header = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "nav.navbar")
        )
    )

    driver.execute_script(
        "arguments[0].scrollIntoView(true);", header
    )

    print("Header Height:", header.size["height"])

    header.screenshot("header_screenshot.png")

    print("Header screenshot saved successfully.")

finally:
    driver.quit()

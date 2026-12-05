from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    driver.maximize_window()

    wait = WebDriverWait(driver, 15)

    enable_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    enable_btn.click()
    print("Enable After button clicked successfully.")

    color_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "colorChange"))
    )
    color_btn.click()
    print("Color Change button clicked successfully.")

    visible_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    visible_btn.click()
    print("Visible After button clicked successfully.")

    print("All dynamic buttons interacted successfully.")

finally:
    driver.quit()

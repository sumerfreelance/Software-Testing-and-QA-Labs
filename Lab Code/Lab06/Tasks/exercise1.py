from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    driver.get("https://www.google.com")
    time.sleep(3)

    driver.save_screenshot("google_screenshot.png")
    print("Google screenshot saved successfully.")

    driver.get("https://www.wikipedia.org")
    time.sleep(3)

    driver.save_screenshot("wikipedia_screenshot.png")
    print("Wikipedia screenshot saved successfully.")

    driver.get("https://www.w3schools.com")
    time.sleep(3)

    driver.save_screenshot("w3schools_screenshot.png")
    print("W3Schools screenshot saved successfully.")

finally:
    driver.quit()

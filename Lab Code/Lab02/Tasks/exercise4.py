from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")
time.sleep(3)

username_id = driver.find_element(By.ID, "username")
print("Username field found using ID.")

username_name = driver.find_element(By.NAME, "username")
print("Username field found using NAME.")

username_css = driver.find_element(By.CSS_SELECTOR, "#username")
print("Username field found using CSS SELECTOR.")

driver.quit()

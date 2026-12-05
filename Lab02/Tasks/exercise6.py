from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_tables.asp")
time.sleep(3)

xpath_expression = "//table[@id='customers']//tr[3]/td[2]"

cell = driver.find_element(By.XPATH, xpath_expression)
print("Located Table Cell Text:", cell.text)

driver.quit()

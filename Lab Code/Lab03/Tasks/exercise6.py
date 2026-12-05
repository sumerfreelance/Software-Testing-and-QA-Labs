from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/dropdown")
driver.maximize_window()
time.sleep(3)

dropdown_element = driver.find_element(By.ID, "dropdown")

dropdown = Select(dropdown_element)

dropdown.select_by_visible_text("Option 1")
print("Selected by Visible Text:", 
      dropdown.first_selected_option.text)

time.sleep(1)

dropdown.select_by_index(2)
print("Selected by Index:", 
      dropdown.first_selected_option.text)

time.sleep(1)

dropdown.select_by_value("1")
print("Selected by Value:", 
      dropdown.first_selected_option.text)

driver.quit()

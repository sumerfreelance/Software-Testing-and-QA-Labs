from selenium import webdriver
import time

driver = webdriver.Chrome()
time.sleep(2)
driver.maximize_window()
time.sleep(2)

driver.get("https://www.google.com")
print("First Website:")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

driver.get("https://www.wikipedia.org")
print("\nSecond Website:")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(2)

driver.back()
time.sleep(2)
print("\nAfter Back:")
print("Title:", driver.title)

driver.forward()
time.sleep(2)
print("\nAfter Forward:")
print("Title:", driver.title)

driver.refresh()
time.sleep(2)
print("\nAfter Refresh:")
print("Title:", driver.title)

driver.quit()

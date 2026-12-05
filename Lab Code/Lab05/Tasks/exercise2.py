from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver1 = webdriver.Chrome()

try:
    driver1.implicitly_wait(10)

    driver1.get("https://demoqa.com/dynamic-properties")

    start_time = time.perf_counter()

    element1 = driver1.find_element(By.ID, "visibleAfter")

    implicit_time = time.perf_counter() - start_time

    print("Implicit Wait Element:", element1.text)
    print("Implicit Wait Time:", round(implicit_time, 2), "seconds")

finally:
    driver1.quit()

driver2 = webdriver.Chrome()

try:
    driver2.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver2, 10)

    start_time = time.perf_counter()

    element2 = wait.until(
        EC.presence_of_element_located((By.ID, "visibleAfter"))
    )

    explicit_time = time.perf_counter() - start_time

    print("\nExplicit Wait Element:", element2.text)
    print("Explicit Wait Time:", round(explicit_time, 2), "seconds")

finally:
    driver2.quit()

print("\n----- Wait Comparison -----")

print("Implicit Wait:", round(implicit_time, 2), "seconds")
print("Explicit Wait:", round(explicit_time, 2), "seconds")

if implicit_time < explicit_time:
    print("Implicit Wait located the element faster.")
elif explicit_time < implicit_time:
    print("Explicit Wait located the element faster.")
else:
    print("Both waits took approximately the same time.")

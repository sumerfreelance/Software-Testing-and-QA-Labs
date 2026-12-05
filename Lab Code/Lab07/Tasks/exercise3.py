from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path
import time

html_code = """
<!DOCTYPE html>
<html>
<head>
    <title>Password Confirmation Validation</title>
</head>
<body>
    <h2>Registration Form</h2>

    <form id="registrationForm">
        <label>Password:</label><br>
        <input type="password" id="password" required>
        <br><br>

        <label>Confirm Password:</label><br>
        <input type="password" id="confirmPassword" required>
        <br><br>

        <button type="submit">Register</button>
    </form>

    <p id="errorMessage" style="color: red;"></p>

    <script>
        document.getElementById("registrationForm")
        .addEventListener("submit", function(event) {

            event.preventDefault();

            let password = document.getElementById("password").value;
            let confirmPassword = document.getElementById("confirmPassword").value;

            let message = document.getElementById("errorMessage");

            if (password !== confirmPassword) {
                message.textContent = "Passwords do not match!";
            } else {
                message.textContent = "Registration successful!";
            }
        });
    </script>
</body>
</html>
"""

html_file = Path(__file__).resolve().parent / "registration_form.html"
html_file.write_text(html_code, encoding="utf-8")

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    driver.get(html_file.as_uri())

    wait = WebDriverWait(driver, 10)

    password = wait.until(
        EC.visibility_of_element_located((By.ID, "password"))
    )

    confirm_password = driver.find_element(
        By.ID, "confirmPassword"
    )

    password.send_keys("Umer12345")
    confirm_password.send_keys("Umer67890")

    print("Password entered: Umer12345")
    print("Confirm Password entered: Umer67890")

    register_button = driver.find_element(
        By.XPATH, "//button[@type='submit']"
    )
    register_button.click()

    error_message = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "errorMessage")
        )
    )
    time.sleep(2)

    print("\nValidation Message:", error_message.text)

    if error_message.text == "Passwords do not match!":
        print("PASS: Password mismatch validation is working.")

        screenshot_path = (
            Path(__file__).resolve().parent
            / "password_validation.png"
        )

        driver.save_screenshot(str(screenshot_path))
        print("Screenshot saved:", screenshot_path.name)

    else:
        print("FAIL: Password mismatch validation is not working.")

finally:
    driver.quit()

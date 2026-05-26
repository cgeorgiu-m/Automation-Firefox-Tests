import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    # Setup
    browser = webdriver.Firefox()
    yield browser
    # Teardown
    browser.quit()


def test_javascript_alert(driver):
    # Step 1: Navigate to the target URL
    print("\nNavigating to the JS alerts page...")
    driver.get("https://testpages.eviltester.com/pages/basics/alerts-javascript/")

    # Step 2: Locate and click the "Show alert box" button
    print("Clicking the 'Show alert box' button...")
    show_alert_btn = WebDriverWait(driver, 10).until(
        # The specific button on this page has the ID 'alertexamples'
        EC.element_to_be_clickable((By.ID, "alertexamples"))
    )
    show_alert_btn.click()

    # Step 3: Wait for the alert to appear
    print("Waiting for the JavaScript alert to appear...")
    # Notice we use a specific Expected Condition for alerts!
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch Selenium's focus from the main HTML page to the native alert modal
    alert = driver.switch_to.alert

    # Step 4: Verify the expected result
    print(f"Alert found with text: '{alert.text}'")
    assert alert.text == "I am an alert box!", f"Assertion failed: Text was '{alert.text}'"

    # Best Practice: Click "OK" on the alert to close it so it doesn't block future actions
    alert.accept()
    print("✅ Alert verified and closed successfully.")
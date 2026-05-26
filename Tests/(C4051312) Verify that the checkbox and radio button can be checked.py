import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# The Pytest Fixture handles the setup and teardown cleanly
@pytest.fixture
def driver():
    # 1. SETUP: Initialize the driver before the test starts
    browser = webdriver.Firefox()

    # Hand the browser over to the test function
    yield browser

    # 2. TEARDOWN: This is guaranteed to run after the test, pass or fail
    browser.quit()


# Pass the fixture name ('driver') into the test function
def test_checkbox_and_radio(driver):
    # Notice: No try/except blocks! We want errors to bubble up to Pytest.

    print("\nNavigating to the basic inputs page...")
    driver.get("https://testpages.eviltester.com/pages/forms/basic-inputs/")

    print("Locating and clicking the checkbox...")
    checkbox = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='checkbox']"))
    )

    # Click if it isn't already checked
    if not checkbox.is_selected():
        checkbox.click()

    assert checkbox.is_selected() == True, "Assertion failed: Checkbox is NOT checked."

    print("Locating and clicking the radio button...")
    radio_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='radio']"))
    )

    # Click the radio button
    radio_button.click()

    assert radio_button.is_selected() == True, "Assertion failed: Radio button is NOT checked."
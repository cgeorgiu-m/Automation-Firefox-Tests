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


def test_textarea_input(driver):
    # Step 1: Navigate to the target URL
    print("\nNavigating to the text input page...")
    driver.get("https://testpages.eviltester.com/pages/input-elements/other-text/")

    # Step 2: Locate the Text Area
    print("Locating the text area...")
    text_area = WebDriverWait(driver, 10).until(
        # Grabs the primary textarea on the page
        EC.presence_of_element_located((By.CSS_SELECTOR, "textarea"))
    )

    # Step 3: Type "test" into the text area
    print("Clearing existing text and typing 'test'...")
    # Best Practice: Always clear a text box before typing into it!
    text_area.clear()
    text_area.send_keys("test")

    # Step 4: Verify the value is correctly set
    print("Verifying the text area value...")
    # Read the internal 'value' attribute to see what is actually inside the box
    actual_value = text_area.get_attribute("value")

    # Assert that the value inside the box matches our expected text
    assert actual_value == "test", f"Assertion failed: Expected 'test', but got '{actual_value}'"

    print("✅ Text area value successfully set and verified.")
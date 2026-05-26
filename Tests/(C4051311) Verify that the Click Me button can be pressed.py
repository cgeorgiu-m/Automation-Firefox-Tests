from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_click_me_button():
    # 1. Initialize the Firefox WebDriver
    driver = webdriver.Firefox()

    try:
        # Step 1: Navigate to the target URL
        print("Navigating to test page...")
        driver.get("https://testpages.eviltester.com/pages/basics/basic-web-page/")

        # Step 2: Click on the "Click Me" button
        # We wait up to 10 seconds for the button to be clickable on the page
        print("Waiting for 'Click Me' button...")
        button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Click Me')]"))
        )
        button.click()
        print("Button clicked.")

        # Step 3: Verify the success message is displayed
        # We wait for the specific text to become visible on the page
        print("Verifying success message...")
        message_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//*[text()='You clicked the button!']"))
        )

        # The final assertion to strictly validate the expected result
        assert message_element.text == "You clicked the button!", f"Assertion failed. Found text: {message_element.text}"

        print("✅ Test Passed: The button was clicked and the expected message was displayed.")

    except Exception as e:
        print(f"❌ Test Failed: An error occurred.\n{e}")

    finally:
        # 4. Clean up: Always close the browser, even if the test fails
        driver.quit()


if __name__ == "__main__":
    test_click_me_button()
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    driver.get("https://browserleaks.com/ssl")
    driver.maximize_window()

    # Waiting for the table to load
    wait = WebDriverWait(driver, 20)

    target_row_xpath = "//td[contains(., 'TLS 1.0')]/parent::tr"

    print("Identifying TLS 1.0...")
    row = wait.until(EC.presence_of_element_located((By.XPATH, target_row_xpath)))

    # Extracting the text from the row
    row_text = row.text
    print(f"Detected complete row: {row_text}")

    if "Disabled" in row_text and "Good" in row_text:
        print("✅ TEST PASSED: TLS 1.0 is Disabled (Good).")
    else:
        print(f"❌ TEST FAILED: The status found is: {row_text}")

except Exception as e:
    print(f"Error: {e}")
finally:
    driver.quit()
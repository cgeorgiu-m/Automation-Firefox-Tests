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

    # Așteptăm ca tabelul să fie încărcat
    wait = WebDriverWait(driver, 20)

    # În imagine se vede clar textul "TLS 1.0".
    # Vom folosi un selector care caută orice element ce conține acest text,
    # apoi merge la rândul părinte și caută coloana cu statusul.
    target_row_xpath = "//td[contains(., 'TLS 1.0')]/parent::tr"

    print("Identificare rând TLS 1.0...")
    row = wait.until(EC.presence_of_element_located((By.XPATH, target_row_xpath)))

    # Extragem tot textul din acel rând
    row_text = row.text
    print(f"Rând detectat complet: {row_text}")

    # Verificarea (Assertion)
    # Verificăm dacă în textul rândului apare "Disabled" și "Good"
    if "Disabled" in row_text and "Good" in row_text:
        print("✅ TEST PASSED: TLS 1.0 este Disabled (Good).")
    else:
        print(f"❌ TEST FAILED: Statusul găsit este: {row_text}")

except Exception as e:
    print(f"Eroare: {e}")
finally:
    driver.quit()
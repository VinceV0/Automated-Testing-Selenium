# Vince Vagay 30036567 Automated Testing Part 3 Portfolio
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
# Blackbox AI Coded and Gemini Coded
# This test represents using the search bar at the top to search for a specific keyword
def add_item_to_cart():
    # Set up Chrome options for 80% zoom
    options = Options()
    options.add_argument("--force-device-scale-factor=0.8")

    # Set up the Chrome driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        # Load Amazon
        driver.get("https://www.amazon.com.au")

        # Click on the Amazon logo
        logo = driver.find_element(By.ID, "nav-bb-logo")
        driver.execute_script("arguments[0].click();", logo)

        # Wait for the search box to be present
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
        )
        search_box.send_keys("laptop")

        # Click the search button
        search_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "nav-search-submit-button"))
        )
        search_button.click()
        
        # Keep the browser open for a few seconds to verify the result
        time.sleep(10)

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    add_item_to_cart()

# Vince Vagay 30036567 Automated Testing Part 3 Portfolio
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time
# Blackbox AI and Gemini Coded
# Testing for changing the currency from NZD to AUD
def change_currency_to_aud():
    # Set up Chrome options for 80% zoom
    options = Options()
    options.add_argument("--force-device-scale-factor=0.8")

    # Set up the Chrome driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        # Open Amazon Australia
        driver.get("https://www.amazon.com.au/b?node=4913308051&ref=sr_nr_n_4&currency=NZD")

        # Click on the language selector link
        icp_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.icp-link-style-2'))
        )
        icp_link.click()

        # Wait for the currency dropdown in the flyout
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'span.a-button-text.a-declarative[data-action="a-dropdown-button"]')))

        # Click on the currency dropdown
        currency_dropdown = driver.find_element(By.CSS_SELECTOR, 'span.a-button-text.a-declarative[data-action="a-dropdown-button"]')
        currency_dropdown.click()

        # Wait for options and select AUD
        aud_option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "icp-currency-dropdown_1"))
        )
        aud_option.click()

        # Click the save button
        save_button = driver.find_element(By.CSS_SELECTOR, 'input.a-button-input[type="submit"][aria-labelledby="icp-save-button-announce"]')
        save_button.click()

        # Wait to see the result
        time.sleep(20)

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    change_currency_to_aud()

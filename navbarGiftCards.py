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
# This test represents using the navigation bar and clicking a link on it in this case "Gift Cards"
def navbar_books_test():
    # Set up Chrome options for 80% zoom and maximize window
    options = Options()
    options.add_argument("--force-device-scale-factor=0.8")

    # Set up the Chrome driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    WAIT_TIME = 15

    try:
        # Load Amazon
        driver.get("https://www.amazon.com.au")
        time.sleep(2)  # Wait for page to load

        # Click on the Amazon logo
        logo = driver.find_element(By.ID, "nav-bb-logo")
        driver.execute_script("arguments[0].click();", logo)

        # Click on Fashion in the navigation bar
        fashion = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Gift Cards"))
        )
        fashion.click()
        time.sleep(10)

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close the browser
        print("Closing the browser.")
        driver.quit()

if __name__ == "__main__":
    # Call the updated function
    navbar_books_test()
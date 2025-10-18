# Vince Vagay 30036567 Automated Testing Part 3 Portfolio
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
# Blackbox AI Coded and Gemini Coded
# This test represents the user logging in and going to a product page then adding it to the 'Wish List'
def add_to_wishlist():
    # Set up Chrome options for 80% zoom
    options = Options()
    options.add_argument("--force-device-scale-factor=0.8")
    # Set up the Chrome driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    # GUARANTEED LOGIN URL
    LOGIN_URL_AU = "https://www.amazon.com.au/ap/signin?openid.pape.max_auth_age=0&openid.return_to=https%3A%2F%2Fwww.amazon.com.au%2F%3Fref_%3Dnav_signin&openid.identity=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.assoc_handle=auflex&openid.mode=checkid_setup&openid.claimed_id=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.ns=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0"
    WAIT_TIME = 15
    # Navigate directly to the sign-in URL
    driver.get(LOGIN_URL_AU)
    print("Directly navigated to the Amazon Sign-In page.")
    
    # Wait for the email input field
    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "ap_email"))
    )
    email_input.send_keys("vincetestingacc@gmail.com")
    
    # Click Continue Button
    # Wait for the 'Continue' button to be clickable by its ID
    continue_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "continue"))
    )

    # Click the button
    continue_button.click()

    # Wait for the password input field
    password_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "ap_password"))
    )
    password_input.send_keys("Thisisatest1234")

    # Press ENTER to sign in
    password_input.send_keys(Keys.ENTER)

    # Wait to see the result
    time.sleep(2)

    try:
        # Load Amazon
        driver.get("https://www.amazon.com.au/gp/product/B001OTA66O?smid=ANEGB3WVEVKZB&psc=1")

        # Add to wishlist
        WISHLIST_BUTTON_ID = "add-to-wishlist-button-submit"
        
        # 1. Wait for the button to be clickable by its ID
        wishlist_button = WebDriverWait(driver, WAIT_TIME).until(
            EC.element_to_be_clickable((By.ID, WISHLIST_BUTTON_ID))
        )
        
        # 2. Use JavaScript to execute the click (guaranteed action)
        driver.execute_script("arguments[0].click();", wishlist_button)
        print("Successfully clicked 'Add to Wish List' button using JavaScript.")

        # Keep the browser open for a few seconds to verify the result
        time.sleep(10)

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    add_to_wishlist()

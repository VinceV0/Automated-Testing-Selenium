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
# This test the login for Amazon.com.au then view the order history

# GUARANTEED LOGIN URL
LOGIN_URL_AU = "https://www.amazon.com.au/ap/signin?openid.pape.max_auth_age=0&openid.return_to=https%3A%2F%2Fwww.amazon.com.au%2F%3Fref_%3Dnav_signin&openid.identity=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.assoc_handle=auflex&openid.mode=checkid_setup&openid.claimed_id=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.ns=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0"

def login_email():
    # Set up Chrome options for 80% zoom
    options = Options()
    options.add_argument("--force-device-scale-factor=0.8")

    # Set up the Chrome driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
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

        # Wait to ensure the home page loads after login
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "nav-logo"))
        )
        print("Successfully landed on Amazon homepage.")

        # --- STEP 1: Click the Account/List Navigation Link ---
        
        # The target is the span inside the container
        ACCOUNT_LINK_ID = "nav-link-accountList-nav-line-1"

        # Wait for the account link to be clickable
        account_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, ACCOUNT_LINK_ID))
        )
        
        # Click the link to go to the "Your Account" page
        account_link.click()
        print("Clicked the 'Hello Vince' account link, navigating to Your Account.")
        
        # Wait for the Your Account page to load (checking for a common element ID there)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "a-page"))
        )
        
        # --- STEP 2: Click the 'Your Orders' Card ---
        
        # We will use the URL from the HTML snippet you provided for guaranteed navigation
        ORDERS_URL = "https://www.amazon.com.au/gp/your-account/order-history?ref_=ya_d_c_yo"
        
        # Navigate directly to the Orders URL
        driver.get(ORDERS_URL)

        # Use XPath to find the link based on its exact visible text
        YEAR_LINK_XPATH = "//a[normalize-space()='View orders in 2025']"
        
        # 1. Wait for the link to be clickable
        year_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, YEAR_LINK_XPATH))
        )
        
        # 2. Click the link
        year_link.click()
        print("Successfully clicked 'View orders in 2025' link.")

        # Wait to see the result
        time.sleep(100)

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    login_email()
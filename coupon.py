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
# Blackbox AI Coded HEAVILY coded with Google Gemini
# Logging in and then
# Testing for inputting a coupon code in the Checkout Page
def add_to_cart_and_checkout():
    # Set up Chrome options for 80% zoom
    options = Options()
    options.add_argument("--force-device-scale-factor=0.8")

    # Set up the Chrome driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    # GUARANTEED LOGIN URL
    LOGIN_URL_AU = "https://www.amazon.com.au/ap/signin?openid.pape.max_auth_age=0&openid.return_to=https%3A%2F%2Fwww.amazon.com.au%2F%3Fref_%3Dnav_signin&openid.identity=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.assoc_handle=auflex&openid.mode=checkid_setup&openid.claimed_id=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.ns=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0"
    WAIT_TIME = 15

    try:
        # Navigate directly to the sign-in URL
        driver.get(LOGIN_URL_AU)
        print("Directly navigated to the Amazon Sign-In page.")

        # Wait for the email input field on the new login page (this is now guaranteed to work)
        email_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "ap_email"))
        )
        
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
        time.sleep(3)

        # 1. Load the search results page and add the first item (Quantity is 1)
        search_url = "https://www.amazon.com.au/s?k=pen"
        print(f"Navigating to search results: {search_url}")
        driver.get(search_url)

        ADD_TO_CART_SELECTOR = "button[name='submit.addToCart']"
        print("Adding the first item to the cart (Quantity = 1)...")

        add_to_cart_button = WebDriverWait(driver, WAIT_TIME).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ADD_TO_CART_SELECTOR))
        )
        add_to_cart_button.click()
        print("Item successfully added once.")

        # 2. Navigate to the Shopping Cart
        print("\nNavigating to the Shopping Cart...")
        CART_BUTTON_ID = "nav-cart"
        cart_button = WebDriverWait(driver, WAIT_TIME).until(
            EC.element_to_be_clickable((By.ID, CART_BUTTON_ID))
        )
        cart_button.click()
        print("Successfully navigated to the Shopping Cart page.")

        # Proceed to checkout
        checkout_button = WebDriverWait(driver, WAIT_TIME).until(
            EC.element_to_be_clickable((By.XPATH, "//input[@name='proceedToRetailCheckout']"))
        )
        checkout_button.click()
        print("Proceeded to checkout.")

        PICKUP_BUTTON_XPATH = "//span[contains(text(), 'Find a pickup location nearby')]/ancestor::span/input"
        
        # 1. Wait for the button element to be present and clickable
        pickup_button = WebDriverWait(driver, WAIT_TIME).until(
            EC.element_to_be_clickable((By.XPATH, PICKUP_BUTTON_XPATH))
        )
        
        # 2. Use JavaScript to execute the click (guaranteed action)
        driver.execute_script("arguments[0].click();", pickup_button)
        print("Successfully clicked 'Find a pickup location nearby' button.")

        # Use CSS Selector targeting the stable placeholder attribute
        POSTAL_INPUT_SELECTOR = 'input[placeholder="Enter an address, postal code, or landmark"]'
        
        # 1. Wait for the new postal code input field to appear
        postal_input = WebDriverWait(driver, WAIT_TIME).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, POSTAL_INPUT_SELECTOR))
        )
        
        # 2. Input the value "5012"
        postal_input.send_keys("5012")
        print("Successfully input '5012' into the postal code field.")

        FIRST_SUGGESTION_ID = "suggestion-1"
        
        # 1. Wait for the specific suggestion to be present and clickable
        first_option = WebDriverWait(driver, WAIT_TIME).until(
            # The <li> element itself should be clickable to select the address
            EC.element_to_be_clickable((By.ID, FIRST_SUGGESTION_ID))
        )
        
        # 2. Click the suggestion
        first_option.click()

        # Use CSS Selector to target the submit button by its value
        PICKUP_BUTTON_SELECTOR = 'input[type="submit"][value="Pick up here"]'
        
        # 1. Wait for the "Pick up here" button to be clickable
        pick_up_here_button = WebDriverWait(driver, WAIT_TIME).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, PICKUP_BUTTON_SELECTOR))
        )
        
        # 2. Use JavaScript to execute the click (guaranteed action)
        driver.execute_script("arguments[0].click();", pick_up_here_button)
        print("Successfully clicked the 'Pick up here' button.")

        COUPON_INPUT_NAME = "ppw-claimCode"
        COUPON_CODE = "INVALIDCODE"

        # 1. Wait for the coupon input field to appear by its name
        coupon_input = WebDriverWait(driver, WAIT_TIME).until(
            EC.presence_of_element_located((By.NAME, COUPON_INPUT_NAME))
        )
        
        # 2. Input the coupon code
        coupon_input.send_keys(COUPON_CODE)
        print(f"Successfully input coupon code: {COUPON_CODE}")
        
        # 3. Press the ENTER key on the input field to submit the form (which triggers the 'Apply')
        coupon_input.send_keys(Keys.ENTER)
        print("Successfully submitted the coupon form using the ENTER key.")

        # Wait to see the result
        time.sleep(100)

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close the browser
        print("Closing the browser.")
        driver.quit()

if __name__ == "__main__":
    # Call the updated function
    add_to_cart_and_checkout()
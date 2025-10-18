# Vince Vagay 30036567 Automated Testing Part 3 Portfolio
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from selenium.webdriver.common.keys import Keys
import time
# Blackbox AI Coded and Gemini Coded
# This puts a product into the cart and increments the quantity by one so that we can check that it qualifies for FREE delivery.
def increment_item_quantity_to_two():
    options = Options()
    options.add_argument("--force-device-scale-factor=0.8")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, 20)
    TARGET_QUANTITY = 5
    
    # --- ROBUST Locators for the Cart Page ---
    QUANTITY_INPUT_CSS = "input[name^='quantity.C']" 
    INCREMENT_BUTTON_CSS = "button[data-a-selector='increment']"

    try:
        # 1. Load the search results page and add the first item (Quantity is 1)
        search_url = "https://www.amazon.com.au/s?k=anker+charger&crid=30PY453K1MLFT&sprefix=anker+charg%2Caps%2C209&ref=nb_sb_noss_2"
        print(f"Navigating to search results: {search_url}")
        driver.get(search_url)

        ADD_TO_CART_SELECTOR = "button[name='submit.addToCart']"
        print("Adding the first item to the cart (Quantity = 1)...")
        
        add_to_cart_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ADD_TO_CART_SELECTOR))
        )
        add_to_cart_button.click()
        print("Item successfully added once.")
        
        # 2. Navigate to the Shopping Cart
        print("\nNavigating to the Shopping Cart...")
        CART_BUTTON_ID = "nav-cart"
        cart_button = wait.until(
            EC.element_to_be_clickable((By.ID, CART_BUTTON_ID))
        )
        cart_button.click()
        print("Successfully navigated to the Shopping Cart page.")
        
        # 3. Increment the Quantity
        print(f"\nAttempting to increment quantity from 1 to {TARGET_QUANTITY}...")
        
        clicks_needed = TARGET_QUANTITY - 1 
        
        for i in range(clicks_needed):
            expected_quantity = 2
            
            try:
                # 3a. Locate the Increment (+) button (MUST BE FRESH)
                increment_button = wait.until(
                    EC.element_to_be_clickable((
                        By.CSS_SELECTOR, 
                        INCREMENT_BUTTON_CSS
                    ))
                )
                
                # ***Click AND Send ENTER***
                increment_button.click()
                increment_button.send_keys(Keys.ENTER)
                
                print(f"Clicked and sent ENTER. Waiting for quantity to reach {expected_quantity}...")
                
                # 3b. Explicitly wait for the quantity value to change
                wait.until(
                    EC.text_to_be_present_in_element_value(
                        (By.CSS_SELECTOR, QUANTITY_INPUT_CSS), str(expected_quantity)
                    )
                )
                
                print(f"Quantity successfully confirmed at {expected_quantity}.")
                
                # Brief rest to ensure the DOM fully settles before the next iteration begins
                time.sleep(1) 

            except TimeoutException:
                print(f"FAILED: The quantity input did not confirm the value {expected_quantity} within the timeout. Stopping.")
                
                # Attempt to read the value one last time for diagnosis
                try:
                    current_value_element = driver.find_element(By.CSS_SELECTOR, QUANTITY_INPUT_CSS)
                    current_value = current_value_element.get_attribute('value')
                    print(f"Current input value observed: {current_value}")
                except Exception:
                    print("Could not read current input value for diagnosis.")
                break
            except StaleElementReferenceException:
                print("Element became stale. Retrying current click...")
                continue
            except Exception as e:
                print(f"ERROR during click/wait for quantity {expected_quantity}: {e}")
                break

        print("\nQuantity adjustment process finished.")

        # Keep the browser open for a few seconds to verify the result
        time.sleep(5)

    except TimeoutException:
        print("FAILED: A critical initial element (Add to Cart or Cart button) timed out.")
    except Exception as e:
        print(f"A critical error occurred: {e}")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    increment_item_quantity_to_two()

# Vince Vagay 30036567 Automated Testing Part 3 Portfolio
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
# Blackbox AI Coded and HEAVILY coded with Google Gemini
# Going to the Automotive Replacement Parts section and filtering products by a specific car
# BY FAR the HARDEST to code! - Multiple dropdown options
def filtering():
    # Set up Chrome options for 80% zoom
    options = Options()
    options.add_argument("--force-device-scale-factor=0.8")

    # Set up the Chrome driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        # Load the specific Amazon page
        driver.get("https://www.amazon.com.au/b?node=4957986051")

        # Click on the yellow "Enter a new vehicle" button
        enter_vehicle_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#a-autoid-1 .a-button-input"))
        )
        enter_vehicle_button.click()

        # Wait for the vehicle selection form to load and click on the first dropdown button (Select Vehicle Type)
        first_dropdown_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//span[@class='a-dropdown-prompt' and text()='Select Vehicle Type']"))
        )
        first_dropdown_button.click()

        # Wait for the dropdown options to appear and click on the first option
        first_option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//ul[@class='a-nostyle a-list-link']/li/a[text()='CAR']"))
        )
        first_option.click()
        time.sleep(2)
        print("Successfully selected Vehicle Type CAR")

        # Wait for the second dropdown to become available and click on it (Select Make)
        second_dropdown_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//span[@class='a-dropdown-prompt' and text()='Select Make']"))
        )
        second_dropdown_button.click()
        # Wait for the dropdown options to appear and click
        second_make_option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//ul[@class='a-nostyle a-list-link']/li/a[text()='AUDI']"))
        )
        second_make_option.click()
        time.sleep(2)
        print("Successfully selected Make AUDI")

        # Wait for the third dropdown to become available and click on it (Select Model)
        third_dropdown_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//span[@class='a-dropdown-prompt' and text()='Select Model']"))
        )
        third_dropdown_button.click()
        ######################################################
        # HAD TROUBLE SELECTING DROPDOWN - GEMINI TOOK OVER
        ######################################################
        # XPath: Find the <a> element that contains the exact text 'A4' inside the options list.
        model_option_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, f"//ul[@class='a-nostyle a-list-link']/li/a[text()='{"A4"}']"))
        )
        model_option_link.click()
        print(f"Successfully selected Model A4")
        time.sleep(2)

        # Wait for the fourth dropdown to become available and click on it (Select Year)
        fourth_dropdown_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//span[@class='a-dropdown-prompt' and text()='Select Year']"))
        )
        fourth_dropdown_button.click()
        # Wait for the dropdown options to appear and click on '2023'
        year_option_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//ul[@class='a-nostyle a-list-link']/li/a[text()='2023']"))
        )
        year_option_link.click()
        print("Successfully selected Year 2023")
        time.sleep(2)

        # Wait for the fifth dropdown to become available and click on it (Select Series)
        fifth_dropdown_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//span[@class='a-dropdown-prompt' and text()='Select Series']"))
        )
        fifth_dropdown_button.click()
        # Wait for the dropdown options to appear and click on the first option
        series_option_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//ul[@class='a-nostyle a-list-link']/li/a[text()='35 TFSI Mild Hybrid Sedan FWD (B9,8W2,8WC)']"))
        )
        series_option_link.click()
        print("Successfully selected the first Series option")
        time.sleep(2)

        # Wait for the sixth dropdown to become available and click on it (Select Engine Type)
        sixth_dropdown_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//span[@class='a-dropdown-prompt' and text()='Select Engine type']"))
        )
        sixth_dropdown_button.click()
        # Wait for the dropdown options to appear and click on the first option
        engine_option_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//ul[@class='a-nostyle a-list-link']/li/a[text()='Petrol/Electric 1984cc (110kW) 150PS 2.0L 4Cyl (CVKC,DMSB,DLVB)']"))
        )
        engine_option_link.click()
        print("Successfully selected the first Engine Type option")
        time.sleep(2)
        
        # Wait for the "Filter" button to become available and click on it
        xpath_selector = "//span[@class='a-button a-button-normal a-button-primary']"

        # Wait for the span element to be present
        submit_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, xpath_selector))
        )
        # Use JavaScript to click the button
        driver.execute_script("arguments[0].click();", submit_button)
        # Keep the browser open for a few seconds to verify the result
        time.sleep(10)

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    filtering()

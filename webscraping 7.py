import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException

# Set the path to your Chrome WebDriver executable
chrome_driver_path = 'C:\\Program Files (x86)\\chromedriver.exe'

# Create a new Chrome browser session
with webdriver.Chrome(service=ChromeService(chrome_driver_path)) as driver:
    # Navigate to the URL
    driver.get("google.co.uk")

    # Wait for the cookie consent banner to be present and clickable
    try:
        cookie_banner = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="cookie-banner-btn"]'))
        )
        # Scroll into view
        driver.execute_script("arguments[0].scrollIntoView(true);", cookie_banner)
        # Click the cookie consent button
        cookie_banner.click()
        print("Cookie consent banner dismissed.")
    except TimeoutException:
        print("Cookie consent banner not found or already dismissed.")
    except Exception as e:
        print(f"Error dismissing cookie consent banner: {e}")

    # Create lists to store address and price data
    addresses = []
    prices_list = []

    # Specify the number of pages to scrape
    num_pages = 50

    # Loop through the specified number of pages
    for page in range(num_pages):
        # Find all elements with the class 'article.property-result.clearfix'
        property_results = driver.find_elements(By.CSS_SELECTOR, 'article.property-result.clearfix')

        # Iterate through property results
        for idx, element in enumerate(property_results, start=1):
            try:
                # Extract the text content of h2
                address = element.find_element(By.XPATH, './div/h2').text

                # Extract all p elements within the current property result
                price_elements = element.find_elements(By.XPATH, './div/p')
                prices = [price_element.text for price_element in price_elements]

                # Append the address and prices to the lists
                addresses.extend([address] * len(prices))
                prices_list.extend(prices)
            except StaleElementReferenceException:
                print("StaleElementReferenceException: Element is no longer attached to the DOM.")

        # Check if there is a next page
        next_page_button = None
        try:
            next_page_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.next.icon-right-dir.right'))
            )
        except NoSuchElementException:
            print("No more next pages.")
            break

        if next_page_button and 'disabled' in next_page_button.get_attribute('class'):
            # If the "Next" button is disabled or not found, break out of the loop
            print("No more next pages.")
            break

        # Click the "Next" button using JavaScript to avoid interception
        if next_page_button:
            ActionChains(driver).move_to_element(next_page_button).click().perform()

            # Wait for some time to load the next page
            time.sleep(2)
        else:
            print("Next button not found.")
            break

# Create a DataFrame from the collected data
data = {'Address': addresses, 'Prices': prices_list}
data_df = pd.DataFrame(data)

# Save the data to an Excel file
output_file_path = 'house_prices_data.xlsx'
data_df.to_excel(output_file_path, index=False)

# Print the data
print(data_df)

# Open the Excel file
import os
os.system(f'start excel {output_file_path}')

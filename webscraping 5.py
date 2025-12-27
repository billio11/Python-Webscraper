import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# Set the path to your Chrome WebDriver executable
chrome_driver_path = 'C:\\Program Files (x86)\\chromedriver.exe'

# Create a new Chrome browser session
with webdriver.Chrome(service=ChromeService(chrome_driver_path)) as driver:
    # Navigate to the URL
    driver.get("https://espc.com/house-prices/edinburgh")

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

    # Create a dictionary to store the mapping of addresses to prices
    address_price_mapping = {}

    # Specify the number of pages to scrape
    num_pages = 3

    # Loop through the specified number of pages
    for page in range(num_pages):
        # Find all elements with the class 'article.property-result'
        property_results = driver.find_elements(By.CSS_SELECTOR, 'article.property-result')

        # Iterate through property results
        for idx, element in enumerate(property_results, start=1):
            # Extract address
            address = element.find_element(By.CSS_SELECTOR, 'h2.property-result__address').text

            # Find all price elements associated with the current address
            price_elements = element.find_elements(By.XPATH,
                './/div[contains(@class, "ros-record")]/div[contains(@class, "record-section") and contains(@class, "record-price")]//p[@class="price"]')

            # Extract prices as a list
            prices = [price.text for price in price_elements]

            # Store the mapping
            if address in address_price_mapping:
                address_price_mapping[address].extend(prices)
            else:
                address_price_mapping[address] = prices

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

        # Click the "Next" button
        if next_page_button:
            next_page_button.click()
            # Wait for some time to load the next page
            time.sleep(2)
        else:
            print("Next button not found.")
            break

    # Convert the address_price_mapping to a list of dictionaries
    data_list = [{'Address': address, 'Prices': prices} for address, prices in address_price_mapping.items()]

    # Create a DataFrame from the list of dictionaries
    data_df = pd.DataFrame(data_list)

    # Print the data
    print(data_df)

    # Save the data to an Excel file
    output_file_path = 'house_prices_data.xlsx'
    data_df.to_excel(output_file_path)

    # Open the Excel file
    import os
    os.system(f'start excel {output_file_path}')

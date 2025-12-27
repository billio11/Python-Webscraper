from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
import pandas as pd

# Set the path to your Chrome WebDriver executable
chrome_driver_path = 'C:\\Program Files (x86)\\chromedriver.exe'

# Create a new Chrome browser session
with webdriver.Chrome(service=ChromeService(chrome_driver_path)) as driver:
    # Set up an empty DataFrame to store the data
    data_df = pd.DataFrame(columns=['Address', 'Prices'])

    # Specify the number of pages to scrape
    num_pages = 3

    # Flag variable for breaking out of both loops
    should_break = False

    # Navigate to the URL
    driver.get("https://espc.com/house-prices/edinburgh")

    # Loop through the specified number of pages
    for page in range(num_pages):
        # Wait for the cookie consent banner to be present and clickable
        try:
            cookie_banner = WebDriverWait(driver, 5).until(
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

        # Wait for an element to be present on the page
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'h2.property-result__address'))
        )
        # Find all address elements
        address_elements = driver.find_elements(By.CSS_SELECTOR, 'h2.property-result__address')

        # Create a dictionary to store the mapping of addresses to prices
        address_price_mapping = {}

        # Iterate through the address elements
        for address_element in address_elements:
            address = address_element.text

            # Find all price elements associated with the current address
            price_elements = address_element.find_elements(By.XPATH,
                                                           './following-sibling::div[@class="ros-record"]/div[@class="record-section record-price"]//p[@class="price"]')

            # Extract prices
            prices = [price.text for price in price_elements]

            # Store the mapping
            address_price_mapping[address] = prices

        # Print the address-price mapping
        for address, prices in address_price_mapping.items():
            print(f"Address: {address}\nPrices: {', '.join(prices)}\n")

        # Check if there is a next page
        next_page_button = None
        try:
            next_page_button = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.next.icon-right-dir.right'))
            )
        except NoSuchElementException:
            print("No more next pages.")
            should_break = True
            break

        if next_page_button and 'disabled' in next_page_button.get_attribute('class'):
            # If the "Next" button is disabled or not found, break out of the loop
            print("No more next pages.")
            should_break = True
            break

        # Click the "Next" button
        if next_page_button:
            next_page_button.click()
        else:
            print("Next button not found.")
            should_break = True
            break

    # Print the data
    print(data_df)

    # Save the data to an Excel file
    data_df.to_excel('house_prices_data.xlsx', index=False)

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By

# Set the path to your Chrome WebDriver executable
chrome_driver_path = 'C:\\Program Files (x86)\\chromedriver.exe'

# Create a new Chrome browser session
with webdriver.Chrome(service=ChromeService(chrome_driver_path)) as driver:
    # Navigate to the URL
    driver.get("https://espc.com/house-prices/edinburgh")

    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    # Wait for an element to be present on the page
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'h2.property-result__address')))

    # Find all address elements
    address_elements = driver.find_elements(By.CSS_SELECTOR,
                                            'body main#content.search-results.search-results--past-sales div.wrapper div.clearfix div.results-list.col.small_4.medium_9.medium_switch.large_9.large_switch section#propertiesList.search-results__lister article.property-result.clearfix')

    # Create a dictionary to store the mapping of addresses to prices
    address_price_mapping = {}

    # Iterate through the address elements
    for address_element in address_elements:
        address = address_element.find_element(By.CSS_SELECTOR, 'h2.property-result__address').text

        # Find all price elements associated with the current address
        price_elements = address_element.find_elements(By.XPATH,
                                                       './/div[contains(@class, "ros-record")]/div[contains(@class, "record-section") and contains(@class, "record-price")]//p[@class="price"]')

        # Extract prices
        prices = [price.text for price in price_elements]

        # Store the mapping
        address_price_mapping[address] = prices

    # Print the address-price mapping
    for address, prices in address_price_mapping.items():
        print(f"Address: {address}\nPrices: {', '.join(prices)}\n")


from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
import time
import openpyxl

# Function to perform the search and extract the desired text
def search_and_extract(query):
    # Set up Chrome webdriver with Selenium
    with webdriver.Chrome(service=ChromeService(chrome_driver_path)) as driver:
    driver.get("https://www.google.com")
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys(query)
    search_box.send_keys(Keys.RETURN)

    # Wait for the search results to load
    time.sleep(2)

    # Extract the desired text using XPath
    try:
        element = driver.find_element(By.XPATH, '//*[@id="rso"]/div[1]/div/div/div[3]/div/span/text()[5]')
        extracted_text = element.get_attribute("textContent")
    except Exception as e:
        print("Error:", e)
        extracted_text = "N/A"

    # Close the browser
    driver.quit()

    return extracted_text

# List of items to search
items_to_search = ["1 Mentone Terrace, Edinburgh, EH9 2DG bed",
"1, 16 Mayfield Road, Edinburgh, EH9 2NJ bed",
"1/1 Dunbars Close, 137 Canongate, Edinburgh, EH8 8BW bed"]  # Add your items here

# Create a new Excel workbook and sheet
workbook = openpyxl.Workbook()
sheet = workbook.active
sheet.title = "Search Results"
sheet["A1"] = "Item"
sheet["B1"] = "Extracted Text"

# Perform searches for each item and save results to Excel
for i, item in enumerate(items_to_search, start=2):
    extracted_text = search_and_extract(item)
    sheet[f"A{i}"] = item
    sheet[f"B{i}"] = extracted_text

# Save the Excel file
workbook.save("search_results.xlsx")

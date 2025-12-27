from selenium import webdriver

# Set the path to the Chrome WebDriver executable
PATH = "C:\\Program Files (x86)\\chromedriver-win64\\chromedriver.exe"

driver = webdriver.Chrome(PATH)
driver.get("https://stackoverflow.com/questions/50504500/deprecationwarning-invalid-escape-sequence-what-to-use-instead-of-d")

from selenium import webdriver

url = "https://espc.com/house-prices/edinburgh"

driver = webdriver.Chrome()

driver.get(url)

houseinfo = driver.find_element('class',"clearfix")

for houseinfo in houseinfo:
    address = houseinfo.find_element('xpath','./ html / body / main / div / div / div[1] / section[1] / article[1] / div / h2').text
    price = houseinfo.find_element('xpath','./html/body/main/div/div/div[1]/section[1]/article[1]/div/p').text
    print(address,price)
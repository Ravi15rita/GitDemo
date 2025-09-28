import time
from itertools import count

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()
driver.find_element(By.ID,"autosuggest").send_keys("ger")
time.sleep(2)

countries = driver.find_elements(By.XPATH,"//li[@class='ui-menu-item']")
Country_Count = len(countries)
print(Country_Count)

for country in countries:
    if country.text == "Germany":
        country.click()
        break

dropdownvalue = driver.find_element(By.ID,"autosuggest").get_attribute("value")

assert dropdownvalue == "Germany"

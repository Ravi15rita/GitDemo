import time

from selenium import webdriver
from selenium.webdriver.ie.service import Service

driver = webdriver.Chrome()
# driver = webdriver.Firefox()
# driver = webdriver.Firefox()
driver.get("https://rahulshettyacademy.com/")
# Service_obj= Service("/users/raviroshan/downloads/chromedriver.exe")# path of chromedriver downloaded in system
# driver = webdriver.C hrome(service = Service_obj)
driver.maximize_window()
print(driver.title)
print(driver.current_url)

time.sleep(5)
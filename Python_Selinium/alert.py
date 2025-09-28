import time

from selenium import webdriver
from selenium.webdriver.common.by import By

name = "Ravi Roshan"
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

driver.maximize_window()

driver.find_element(By.ID,"name").send_keys(name)

driver.find_element(By.ID,"alertbtn").click()
time.sleep(2)
alert = driver.switch_to.alert
alertText = alert.text
print(alertText)

assert name in alertText
alert.accept()

import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/client/#/auth/login")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.LINK_TEXT,"Forgot password?").click()
driver.find_element(By.XPATH,"//form/div[1]/input").send_keys("demo@gmail.com")
driver.find_element(By.XPATH,"//form/div[2]/input").send_keys("hello@1234567")

driver.find_element(By.XPATH,"//form/div[3]/input").send_keys("hello@1234567")
driver.find_element(By.XPATH,"//button[text()='Save New Password']").click()
time.sleep(3)
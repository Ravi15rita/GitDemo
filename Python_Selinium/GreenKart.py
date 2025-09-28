import time

from selenium import webdriver
from selenium.common import StaleElementReferenceException
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(6)
# 6 seconds is max time out ,if it finds elemnet n 2 sec then 4 sec is saved
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()


driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys("ber")
# driver.find_element(By.CSS_SELECTOR,".search-button")

# btn = driver.find_elements(By.XPATH,"//button[@type='button']")
time.sleep(3)
results = driver.find_elements(By.XPATH,"//div[@class='products']/div")
Count = len(results)
print(Count)
assert Count >0

for result in results:
    try:
        result.find_element(By.XPATH,"div/button").click()
        break
    except StaleElementReferenceException:
        print("StaleElement,retrying...")
        # time.sleep(3)


driver.find_element(By.CSS_SELECTOR,"img[alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
expected_Text= driver.find_element(By.CLASS_NAME,"promoInfo").text
assert expected_Text == "Code applied ..!"
driver.find_element(By.XPATH,"//button[text()='Place Order']").click()

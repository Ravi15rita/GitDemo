import time

from selenium import webdriver
from selenium.common import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(6)
# 6 seconds is max time out ,if it finds elemnet n 2 sec then 4 sec is saved
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()


driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys("ber")
# driver.find_element(By.CSS_SELECTOR,".search-button")

# btn = driver.find_elements(By.XPATH,"//button[@type='button']")
# Text comparision:

Expected_list = ["Cucumber - 1 Kg","Raspberry - 1/4 Kg","Strawberry - 1/4 Kg"]
Actual_List = []
time.sleep(3)
results = driver.find_elements(By.XPATH,"//div[@class='products']/div")
Count = len(results)
print(Count)
assert Count >0

for result in results:
    try:
        Actual_List.append(result.find_element(By.XPATH,"h4").text)
        result.find_element(By.XPATH,"div/button").click()
        # break
    except StaleElementReferenceException:
        print("StaleElement,retrying...")
        time.sleep(3)
print("Actual List : ",Actual_List)
print("Expected List : ",Expected_list)

assert Expected_list == Actual_List


driver.find_element(By.CSS_SELECTOR,"img[alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")

#Sum Validations:


prices  = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(5) p")
Sum = 0
for price in prices:
    Sum = Sum + int(price.text)
print(Sum)

Total_Amt = int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)

assert Sum == Total_Amt
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".promoInfo")))
# wait.until(expected_conditions.text_to_be_present_in_element((By.CSS_SELECTOR, ".promoInfo"), ""))
# wait = WebDriverWait(driver,10)
# print(driver.find_element(By.CSS_SELECTOR, ".promoInfo").text)

# Check Total Amount after discount is lesser than the Total amount:
Total_amount = int(driver.find_element(By.XPATH,"//span[@class='totAmt']").text)
Total_After_discount = float(driver.find_element(By.XPATH,"//span[@class='discountAmt']").text)

if Total_amount > Total_After_discount:
    print(f"Total_amount {Total_amount} is greater than the Total_After_discount {Total_After_discount}")

assert Total_amount > Total_After_discount

print(driver.find_element(By.CSS_SELECTOR, ".promoInfo").text)

# assert expected_Text == "Code applied ..!"



driver.find_element(By.XPATH,"//button[text()='Place Order']").click()


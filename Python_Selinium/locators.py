import time


from select import select
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
print(driver.title)
#XPATH = //tagname[@attribute='value']
#CSS = tagname[attribute='value']
# CSS = #id
# CSS = .className
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,"input[name='name']").send_keys("Ravi Roshan")
driver.find_element(By.NAME, "email").send_keys("raviroshan2496@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("1234567")
driver.find_element(By.ID, "exampleCheck1").click()
driver.save_screenshot("webpage.png")
driver.get_screenshot_as_file("fullpage2.png")

driver.find_element(By.CSS_SELECTOR, "#inlineRadio1").click()
# Static Dropdown:

dropDown = Select(driver.find_element(By.ID,"exampleFormControlSelect1"))
dropDown.select_by_index(1)
dropDown.select_by_visible_text("Female")
driver.find_element(By.XPATH,"//input[@type='submit']").click()
message = driver.find_element(By.CLASS_NAME,"alert-success").text
print(message)
assert "Success" in message
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("Hello World")
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").clear()



time.sleep(2)
driver.close()
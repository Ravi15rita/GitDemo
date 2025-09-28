from select import select
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.implicitly_wait(4)
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.maximize_window()

driver.find_element(By.LINK_TEXT,"Free Access to InterviewQues/ResumeAssistance/Material").click()


openWindow = driver.window_handles
driver.switch_to.window(openWindow[1])
UserId = driver.find_element(By.LINK_TEXT,"mentor@rahulshettyacademy.com").text
print(UserId)
driver.switch_to.window(openWindow[0])

driver.find_element(By.ID,"username").send_keys(UserId)
driver.find_element(By.ID,"password").send_keys("Ravi@15")
driver.find_element(By.XPATH,"//input[@value='user']").click()

# driver.switch_to.alert.accept()

dropDown = Select(driver.find_element(By.XPATH,"//select[@class='form-control']"))
dropDown.select_by_visible_text("Consultant")

driver.find_element(By.XPATH,"//input[@id='terms']").click()
driver.find_element(By.XPATH,"//input[@id='signInBtn']").click()

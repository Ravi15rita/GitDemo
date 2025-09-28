import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
checkBoxes = driver.find_elements(By.XPATH,"//input[@type='checkbox']")
time.sleep(2)
checkbox_Count = len(checkBoxes)
print(checkbox_Count)
for checkbox in checkBoxes:
    if checkbox.get_attribute('value') =="option2":
        checkbox.click()
        assert checkbox.is_selected()
        break
# RadioButton

Radio_Btn = driver.find_elements(By.XPATH,"//input[@name='radioButton']")
Radio_btnCount= len(Radio_Btn)
print(Radio_btnCount)
for radio in Radio_Btn:
    if radio.get_attribute("value") =="radio2":
        radio.click()
        assert radio.is_selected()
        break

#TestBox Displayed ?
textBox = driver.find_element(By.XPATH,"//input[@name='enter-name']")
assert textBox.is_displayed()

time.sleep(3)

TextBoxes = driver.find_element(By.ID,"displayed-text")
assert TextBoxes.is_displayed()
time.sleep(3)

HideButton = driver.find_element(By.ID,"hide-textbox")
HideButton.click()
print("Hide Button is clicked")
assert not TextBoxes.is_displayed()




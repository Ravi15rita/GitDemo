from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/iframe")
driver.maximize_window()
driver.implicitly_wait(3)
driver.switch_to.frame("mce_0_ifr")
# driver.switch_to.frame(driver.find_element(By.ID, "mce_0_ifr"))
driver.find_element(By.ID,"tinymce").clear()
driver.find_element(By.ID,"tinymce").send_keys("I am able to automate frames now")

driver.switch_to.default_content()
print(driver.find_element(By.CSS_SELECTOR,"h3"))
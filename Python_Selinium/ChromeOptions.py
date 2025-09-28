from selenium import webdriver

 

Chrome_Options = webdriver.ChromeOptions()
Chrome_Options.add_argument("--start-maximized")
# Chrome_Options.add_argument("headless")
Chrome_Options.add_argument("--ignore-certificate-error")
driver = webdriver.Chrome(options=Chrome_Options)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
print(driver.title)

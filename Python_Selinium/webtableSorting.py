from selenium import webdriver

from selenium.webdriver.common.by import By

from Miscellanous import chrome_options

#click on column Header
#collect all vagies name -->webBrowserSortedList
# sort this webBrowserSortedList into webBrowserSortedList

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("headless")

webBrowserSortedList = []
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
driver.maximize_window()
driver.implicitly_wait(4)

driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()
web_Browser_Elements = driver.find_elements(By.XPATH,"//tr/td[1]")

for ele in web_Browser_Elements:
    webBrowserSortedList.append(ele.text)

Original_Veggies= webBrowserSortedList.copy()
webBrowserSortedList.sort()

print("Actual list of veggies",webBrowserSortedList)
print("Actual list of veggies",Original_Veggies)
assert webBrowserSortedList == Original_Veggies





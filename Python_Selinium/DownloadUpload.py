from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import openpyxl

# Opening the browser in Maximized form:
Chrome_Options = webdriver.ChromeOptions()
Chrome_Options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=Chrome_Options)

# global Wait for web_Elements to be fetched before throwing exception:
driver.implicitly_wait(6)

file_path ="C:\\Users\\Ravir\\Downloads\\download.xlsx"
fruit_name = "Apple"
newValue = "999"

# Launch Application Url:
driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")

# Download the excell file from Browser:
driver.find_element(By.ID,"downloadButton").click()

# Downloaded excel file data Manipulation:
def update_excel_data(filePath, searchTerm, colName, new_value):
    book = openpyxl.load_workbook(filePath)
    sheet = book.active
    Dict = {}
# cell = sheet.cell(row=2,column=4)
    rowCount = sheet.max_row
    colCount = sheet.max_column
    print(rowCount)
    print(colCount)

# Iterate through column
    for i in range(1, colCount+1):
        if sheet.cell(row=1,column=i).value == colName:
         Dict["col"] = i

# iterate through entire sheet to fetch a particular cell from the table
    for i in range(1,rowCount+1):
        for j in range(1,colCount+1):
            if sheet.cell(row=i,column=j).value == searchTerm:
             Dict["row"] = i

#Edit the excell with updated Value
    sheet.cell(row= Dict["row"] ,column=Dict["col"]).value=new_value
    book.save(file_path)

#Edit the excell with updated Value:
update_excel_data(file_path, fruit_name,"price", newValue)

#upload file:
file_input = driver.find_element(By.XPATH,"//input[@type='file']")
file_input.send_keys(file_path)
wait = WebDriverWait(driver,5)
toast_element = (By.CSS_SELECTOR,".Toastify__toast-body div:nth-child(2)")
wait.until(expected_conditions.visibility_of_element_located(toast_element))
print(driver.find_element(*toast_element).text)


price_column = driver.find_element(By.XPATH,"//div[text()='Price']").get_attribute("data-column-id")
actual_price = driver.find_element(By.XPATH,"//div[text()='"+fruit_name+"']/parent::div/parent::div/div[@id='cell-"+price_column+"-undefined']").text
print(actual_price)

assert actual_price == newValue
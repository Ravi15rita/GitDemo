from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

def test_e2e():
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    driver.get("https://rahulshettyacademy.com/angularpractice/")
    driver.maximize_window()

    driver.find_element(By.XPATH, "//a[text()='Shop']").click()
    products = driver.find_elements(By.XPATH, "//div[@class='card h-100']")

    for product in products:

        # Xpath Chaining  complete Xpath for product name is "//div[@class='card h-100'/div/h4/a"
        product_name = product.find_element(By.XPATH, "div/h4/a").text

        if product_name == "Blackberry":
            # Xpath Chaining  complete Xpath for cart is "//div[@class='card h-100'/div/button"
            product.find_element(By.XPATH, "div/button").click()

    driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()
    driver.find_element(By.XPATH, "//button[@class='btn btn-success']").click()
    driver.find_element(By.ID, "country").send_keys("ind")

    wait = WebDriverWait(driver, 10)
    wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "India")))
    driver.find_element(By.LINK_TEXT, "India").click()

    driver.find_element(By.XPATH, "//div[@class='checkbox checkbox-primary']").click()
    driver.find_element(By.XPATH, "//input[@type='submit']").click()

    success_Text = driver.find_element(By.CLASS_NAME, "alert-success").text
    print(success_Text)
    assert "Success! Thank you!" in success_Text

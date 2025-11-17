import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Test data for parameterization
credentials = [
    ("standard_user", "secret_sauce"),
    ("problem_user", "secret_sauce"),
    ("performance_glitch_user", "secret_sauce")
]

@pytest.mark.parametrize("username,password", credentials)
def test_sauce_demo(username, password):
    chrome_options = Options()
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)

    # Adding items
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()
    time.sleep(1)

    # Viewing cart
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(2)

    # Checking items in cart
    items = driver.find_elements(By.CLASS_NAME, "inventory_item_name")

    # Removing one item
    driver.find_element(By.ID, "remove-sauce-labs-bike-light").click()
    time.sleep(1)

    # Going back to products page
    driver.find_element(By.ID, "continue-shopping").click()
    time.sleep(1)

    # Opening product detail page and add product
    driver.find_element(By.LINK_TEXT, "Sauce Labs Fleece Jacket").click()
    time.sleep(1)
    driver.find_element(By.ID, "add-to-cart").click()
    time.sleep(1)

    driver.quit()
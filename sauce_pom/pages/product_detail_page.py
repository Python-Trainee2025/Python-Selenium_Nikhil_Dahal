from selenium.webdriver.common.by import By

class ProductDetailPage:
    def __init__(self, driver):
        self.driver = driver
        self.fleece_jacket_link = (By.LINK_TEXT, "Sauce Labs Fleece Jacket")
        self.add_to_cart_button = (By.ID, "add-to-cart")

    def open_fleece_jacket(self):
        self.driver.find_element(*self.fleece_jacket_link).click()

    def add_to_cart(self):
        self.driver.find_element(*self.add_to_cart_button).click()
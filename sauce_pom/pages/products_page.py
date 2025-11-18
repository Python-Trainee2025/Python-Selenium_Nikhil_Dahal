from selenium.webdriver.common.by import By

class ProductsPage:
    def __init__(self, driver):
        self.driver = driver
        self.backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.bike_light = (By.ID, "add-to-cart-sauce-labs-bike-light")
        self.tshirt = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
        self.cart_link = (By.CLASS_NAME, "shopping_cart_link")

    def add_items(self):
        self.driver.find_element(*self.backpack).click()
        self.driver.find_element(*self.bike_light).click()
        self.driver.find_element(*self.tshirt).click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_link).click()
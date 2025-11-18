from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.remove_bike_light = (By.ID, "remove-sauce-labs-bike-light")
        self.continue_shopping = (By.ID, "continue-shopping")

    def remove_item(self):
        self.driver.find_element(*self.remove_bike_light).click()

    def continue_shopping_action(self):
        self.driver.find_element(*self.continue_shopping).click()
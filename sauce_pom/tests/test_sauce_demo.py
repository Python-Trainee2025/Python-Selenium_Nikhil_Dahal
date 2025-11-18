import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.product_detail_page import ProductDetailPage

credentials = [
    ("standard_user", "secret_sauce"),
    ("problem_user", "secret_sauce"),
    ("performance_glitch_user", "secret_sauce")
]

@pytest.mark.parametrize("username,password", credentials)
def test_sauce_demo(driver, username, password):
    driver.get("https://www.saucedemo.com/")

    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    product_detail_page = ProductDetailPage(driver)

    login_page.login(username, password)
    products_page.add_items()
    products_page.go_to_cart()

    cart_page.remove_item()
    cart_page.continue_shopping_action()

    product_detail_page.open_fleece_jacket()
    product_detail_page.add_to_cart()
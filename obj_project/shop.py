from selenium.webdriver.common.by import By

from obj_project.checkout_page import CheckoutPage
from utils.base_page import BasePage


class ShopPage(BasePage):
    SHOP_LINK = (By.LINK_TEXT, "Shop")
    PRODUCT_CARDS = (By.XPATH, "//div[contains(@class,'card h-100')]")
    PRODUCT_NAME = (By.XPATH, ".//h4/a")
    ADD_BUTTON = (By.XPATH, ".//button")
    CART_LINK = (By.CSS_SELECTOR, "a.nav-link.btn-primary")

    def open_shop(self):
        self.click(self.SHOP_LINK)
        return self

    def add_to_cart(self, product_name):
        """Adds the named product. Raises if it is not on the page."""
        self.wait.until(lambda d: len(d.find_elements(*self.PRODUCT_CARDS)) > 0)
        for card in self.driver.find_elements(*self.PRODUCT_CARDS):
            if card.find_element(*self.PRODUCT_NAME).text == product_name:
                card.find_element(*self.ADD_BUTTON).click()
                return self
        raise ValueError(f"Product not found: {product_name}")

    def cart_link_text(self):
        return self.text_of(self.CART_LINK)

    def go_to_cart(self):
        self.click(self.CART_LINK)
        return CheckoutPage(self.driver)

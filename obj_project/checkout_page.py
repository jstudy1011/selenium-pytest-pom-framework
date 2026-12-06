from selenium.webdriver.common.by import By

from utils.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage(BasePage):
    CART_ITEM_NAMES = (By.CSS_SELECTOR, "h4.media-heading a")
    CART_CHECKOUT_BUTTON = (By.CSS_SELECTOR, "button.btn-success")
    COUNTRY_INPUT = (By.ID, "country")
    TERMS_CHECKBOX = (By.CSS_SELECTOR, "div.checkbox")
    SUBMIT = (By.CSS_SELECTOR, "input[type='submit']")
    SUCCESS_ALERT = (By.CSS_SELECTOR, "div.alert-success")

    def cart_item_names(self):
        self.find(self.CART_ITEM_NAMES)
        return [el.text for el in self.driver.find_elements(*self.CART_ITEM_NAMES)]

    def fill_address(self, country, search_text="ind"):
        """Type a few letters, then pick the full country name from the suggestions."""
        self.click(self.CART_CHECKOUT_BUTTON)
        self.type(self.COUNTRY_INPUT, search_text)
        suggestion = self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, country)))
        self.driver.execute_script("arguments[0].click();", suggestion)
        checkbox = self.find(self.TERMS_CHECKBOX)
        self.driver.execute_script("arguments[0].click();", checkbox)
        self.click(self.SUBMIT)

    def success_message(self):
        return self.text_of(self.SUCCESS_ALERT)

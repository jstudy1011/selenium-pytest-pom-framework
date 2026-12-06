from selenium.webdriver.common.by import By

from obj_project.shop import ShopPage
from utils.base_page import BasePage

LOGIN_URL = "https://rahulshettyacademy.com/loginpagePractise/"


class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    TERMS_CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox']")
    SUBMIT = (By.CSS_SELECTOR, "input[type='submit']")
    ERROR_ALERT = (By.CSS_SELECTOR, "div.alert-danger")  # confirm with Inspect if it fails

    def load(self):
        self.open(LOGIN_URL)
        return self

    def _submit_credentials(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.TERMS_CHECKBOX)
        self.click(self.SUBMIT)

    def login(self, username, password):
        """Valid login. Returns the shop page."""
        self._submit_credentials(username, password)
        return ShopPage(self.driver)

    def login_expecting_error(self, username, password):
        """Invalid login. Returns the error text shown on the page."""
        self._submit_credentials(username, password)
        return self.text_of(self.ERROR_ALERT)

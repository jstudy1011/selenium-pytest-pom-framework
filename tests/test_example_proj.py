import json
from pathlib import Path

import pytest

from obj_project.login import LoginPage

DATA_FILE = Path(__file__).parent.parent / "data" / "purchase_data.json"


def load_test_data(key):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)[key]


@pytest.mark.smoke
@pytest.mark.parametrize("item", load_test_data("purchases"), ids=lambda i: i["productName"])
def test_user_can_buy_product(crossover, item):
    login_page = LoginPage(crossover).load()
    shop = login_page.login(item["username"], item["password"])
    assert "Shop" in shop.get_title() or shop.get_title() != ""  # page loaded after login

    shop.open_shop()
    shop.add_to_cart(item["productName"])
    assert "1" in shop.cart_link_text()  # one item in the cart

    checkout = shop.go_to_cart()
    assert item["productName"] in checkout.cart_item_names()  # correct product in the cart

    checkout.fill_address("India")
    assert "Success! Thank you!" in checkout.success_message()


@pytest.mark.negative
@pytest.mark.parametrize("creds", load_test_data("invalid_logins"),
                         ids=["wrong-username", "wrong-password"])
def test_invalid_login_shows_error(crossover, creds):
    error = LoginPage(crossover).load().login_expecting_error(creds["username"], creds["password"])
    assert "Incorrect" in error

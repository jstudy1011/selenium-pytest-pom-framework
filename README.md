# Selenium + Pytest Automation Framework (Page Object Model)

UI automation of the Rahul Shetty Academy practice site (https://rahulshettyacademy.com/loginpagePractise/).

## Covers
- Login, add product to cart, cart verification, checkout and order confirmation
- Data-driven tests: JSON data feeding `pytest.mark.parametrize`
- Negative login tests (wrong username / wrong password)
- Page Object Model with a shared `BasePage` (explicit waits only)
- Browser option (`--browser chrome|firefox`), optional `--headless`
- Failure screenshots embedded in the HTML report

## Structure
```
obj_project/   page objects (login, shop, checkout_page)
utils/         BasePage with wait/click/type helpers
tests/         test_example_proj.py
data/          purchase_data.json
conftest.py    browser fixture, options, failure screenshots
```

## Setup
```
python -m venv .venv
.venv\Scripts\activate          # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```
pytest -s tests/test_example_proj.py                  # Chrome, visible window
pytest --browser firefox --headless
pytest -m smoke
pytest -m negative
pytest -n 4                                            # parallel (pytest-xdist)
```
Report: `reports/report.html`.

Note: the credentials in `data/` are the public demo login published by the practice site.

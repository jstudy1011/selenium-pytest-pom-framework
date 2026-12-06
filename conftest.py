import os
import re

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

REPORTS_DIR = os.path.join(os.path.dirname(__file__), "reports")


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     choices=("chrome", "firefox"), help="browser to run tests in")
    parser.addoption("--headless", action="store_true", help="run without a visible window")


@pytest.fixture
def crossover(request):
    """One fresh browser per test (function scope, safe for pytest-xdist)."""
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    if browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        options.add_argument("--disable-features=PasswordLeakDetection")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        driver = webdriver.Chrome(options=options)
    else:
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)

    driver.set_window_size(1366, 768)
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """On a failed UI test, save a screenshot and embed it in the HTML report."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    driver = item.funcargs.get("crossover")
    if driver is None:
        return

    os.makedirs(REPORTS_DIR, exist_ok=True)
    name = re.sub(r"[^\w.-]", "_", item.nodeid) + ".png"
    driver.save_screenshot(os.path.join(REPORTS_DIR, name))

    pytest_html = item.config.pluginmanager.getplugin("html")
    if pytest_html:
        extra = getattr(report, "extras", [])
        extra.append(pytest_html.extras.png(driver.get_screenshot_as_base64()))
        report.extras = extra

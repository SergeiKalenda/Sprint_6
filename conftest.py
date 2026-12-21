"""Общие фикстуры проекта Sprint_6."""

import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

from pages.home_page import HomePage


@pytest.fixture
def driver():
    """Поднимает отдельный экземпляр Firefox для теста и закрывает его после."""
    options = Options()
    options.add_argument("-headless")
    options.add_argument("--width=1440")
    options.add_argument("--height=1200")

    browser = webdriver.Firefox(options=options)
    try:
        browser.set_page_load_timeout(30)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def home_page(driver):
    """Открывает главную страницу «Самоката» и принимает cookie."""
    page = HomePage(driver).open()
    page.accept_cookies()
    return page

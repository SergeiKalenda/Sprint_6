"""Базовый Page Object: все взаимодействия с WebDriver инкапсулированы здесь."""

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    TIMEOUT = 15

    SCOOTER_LOGO = (By.XPATH, "//a[.//img[@alt='Scooter']]")
    YANDEX_LOGO = (By.XPATH, "//a[.//img[@alt='Yandex']]")

    def __init__(self, driver, timeout=TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @staticmethod
    def _with_params(locator, **params):
        by, value = locator
        return by, value.format(**params)

    def open_url(self, url):
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_url(self, url):
        self.wait.until(EC.url_to_be(url))

    def wait_for_url_contains(self, fragment):
        self.wait.until(EC.url_contains(fragment))

    def has_element(self, locator):
        return bool(self.driver.find_elements(*locator))

    def get_window_handles(self):
        return list(self.driver.window_handles)

    def switch_to_new_window(self, handles_before):
        self.wait.until(
            lambda driver: len(driver.window_handles) > len(handles_before)
        )
        new_handle = next(
            handle
            for handle in self.driver.window_handles
            if handle not in handles_before
        )
        self.driver.switch_to.window(new_handle)

    def _visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def _invisible(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    def _click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def _type(self, locator, text):
        self._visible(locator).send_keys(text)

    def _text(self, locator):
        return self._visible(locator).text.strip()

    def _attach_screenshot(self, name):
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name=name,
            attachment_type=allure.attachment_type.PNG,
        )

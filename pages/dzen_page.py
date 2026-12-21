"""Page Object внешней страницы Яндекса, открываемой по логотипу."""

import allure

from pages.base_page import BasePage


class DzenPage(BasePage):
    EXPECTED_URL = "https://ya.ru/"

    @allure.step("Дождаться главной страницы Яндекса в новом окне")
    def wait_for_home_page(self):
        self.wait_for_url(self.EXPECTED_URL)
        self._attach_screenshot("Главная страница Яндекса в новом окне")
        return self.get_current_url()

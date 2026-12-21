"""Page Object страницы статуса оформленного заказа."""

import allure

from pages.base_page import BasePage


class OrderStatusPage(BasePage):
    @allure.step("Дождаться открытия страницы статуса заказа")
    def wait_until_opened(self):
        self.wait_for_url_contains("/track?t=")
        return self

    @allure.step("Нажать логотип «Самокат»")
    def click_samokat_logo(self):
        self._click(self.SCOOTER_LOGO)

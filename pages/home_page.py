"""Page Object главной страницы «Яндекс.Самоката»."""

import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    BASE_URL = "https://qa-scooter.education-services.ru"

    COOKIE_ACCEPT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='да все привыкли']",
    )
    FAQ_TITLE = (
        By.XPATH,
        "//div[normalize-space()='Вопросы о важном']",
    )
    FAQ_QUESTION = (
        By.XPATH,
        "//div[@id='accordion__heading-{index}']",
    )
    FAQ_ANSWER = (
        By.XPATH,
        "//div[@id='accordion__panel-{index}']/p",
    )
    TOP_ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Header_Nav')]"
        "//button[normalize-space()='Заказать']",
    )
    BOTTOM_ORDER_BUTTON = (
        By.XPATH,
        "//button[contains(@class, 'Button_Middle') "
        "and normalize-space()='Заказать']",
    )
    ORDER_BUTTONS = {
        "top": TOP_ORDER_BUTTON,
        "bottom": BOTTOM_ORDER_BUTTON,
    }

    @allure.step("Открыть главную страницу «Самоката»")
    def open(self):
        self.open_url(self.BASE_URL)
        self._visible(self.FAQ_TITLE)
        return self

    @allure.step("Принять cookie")
    def accept_cookies(self):
        if self.has_element(self.COOKIE_ACCEPT_BUTTON):
            self._click(self.COOKIE_ACCEPT_BUTTON)
            self._invisible(self.COOKIE_ACCEPT_BUTTON)
        return self

    @allure.step("Дождаться открытия главной страницы")
    def wait_until_opened(self):
        self.wait_for_url(self.BASE_URL + "/")
        self._visible(self.FAQ_TITLE)
        return self

    def is_opened(self):
        return (
            self.get_current_url().rstrip("/") == self.BASE_URL
            and self._visible(self.FAQ_TITLE).is_displayed()
        )

    @allure.step("Открыть ответ на вопрос FAQ №{index}")
    def get_faq_answer(self, index):
        self._click(self._with_params(self.FAQ_QUESTION, index=index))
        answer = self._text(self._with_params(self.FAQ_ANSWER, index=index))
        self._attach_screenshot(f"Ответ FAQ №{index + 1}")
        return answer

    @allure.step("Нажать кнопку «Заказать»: {entry_point}")
    def start_order(self, entry_point):
        self._click(self.ORDER_BUTTONS[entry_point])

    @allure.step("Нажать логотип Яндекса")
    def click_yandex_logo(self):
        handles_before = self.get_window_handles()
        self._click(self.YANDEX_LOGO)
        self.switch_to_new_window(handles_before)

"""Page Object формы заказа самоката."""

import re

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class OrderPage(BasePage):
    CUSTOMER_HEADING = (
        By.XPATH,
        "//div[contains(@class, 'Order_Header') "
        "and normalize-space()='Для кого самокат']",
    )
    FIRST_NAME_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder='* Имя']",
    )
    LAST_NAME_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder='* Фамилия']",
    )
    ADDRESS_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder='* Адрес: куда привезти заказ']",
    )
    METRO_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder='* Станция метро']",
    )
    METRO_OPTION = (
        By.XPATH,
        "//button[contains(@class, 'select-search__option')]"
        "[.//div[normalize-space()='{station}']]",
    )
    PHONE_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder='* Телефон: на него позвонит курьер']",
    )
    NEXT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Далее']",
    )
    RENTAL_HEADING = (
        By.XPATH,
        "//div[contains(@class, 'Order_Header') "
        "and normalize-space()='Про аренду']",
    )
    DELIVERY_DATE_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder='* Когда привезти самокат']",
    )
    RENTAL_DROPDOWN = (
        By.CSS_SELECTOR,
        ".Dropdown-control",
    )
    RENTAL_OPTION = (
        By.XPATH,
        "//div[contains(@class, 'Dropdown-option') "
        "and normalize-space()='{period}']",
    )
    SCOOTER_COLOR_LABEL = (
        By.CSS_SELECTOR,
        "label[for='{color}']",
    )
    COMMENT_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder='Комментарий для курьера']",
    )
    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Заказать' "
        "and contains(@class, 'Button_Middle') "
        "and not(contains(@class, 'Button_Inverted'))]",
    )
    CONFIRMATION_TITLE = (
        By.XPATH,
        "//div[contains(@class, 'Order_Modal')]"
        "//div[contains(@class, 'Order_ModalHeader') "
        "and contains(normalize-space(.), 'Хотите оформить заказ?')]",
    )
    CONFIRM_YES_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_Modal')]"
        "//button[normalize-space()='Да']",
    )
    SUCCESS_TITLE = (
        By.XPATH,
        "//div[contains(@class, 'Order_Modal')]"
        "//div[contains(@class, 'Order_ModalHeader') "
        "and contains(normalize-space(.), 'Заказ оформлен')]",
    )
    VIEW_STATUS_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_Modal')]"
        "//button[normalize-space()='Посмотреть статус']",
    )

    @allure.step("Дождаться открытия формы «Для кого самокат»")
    def wait_until_opened(self):
        self._visible(self.CUSTOMER_HEADING)
        return self

    @allure.step("Заполнить данные заказчика")
    def fill_customer_details(self, customer):
        self._type(self.FIRST_NAME_INPUT, customer.first_name)
        self._type(self.LAST_NAME_INPUT, customer.last_name)
        self._type(self.ADDRESS_INPUT, customer.address)
        self._click(self.METRO_INPUT)
        self._type(self.METRO_INPUT, customer.metro[:3])
        self._click(
            self._with_params(self.METRO_OPTION, station=customer.metro)
        )
        self._type(self.PHONE_INPUT, customer.phone)
        return self

    @allure.step("Перейти к форме «Про аренду»")
    def go_to_rental(self):
        self._click(self.NEXT_BUTTON)
        self._visible(self.RENTAL_HEADING)
        return self

    @allure.step("Заполнить детали аренды")
    def fill_rental_details(self, customer):
        date_input = self._visible(self.DELIVERY_DATE_INPUT)
        date_input.click()
        date_input.send_keys(customer.delivery_date.strftime("%d.%m.%Y"))
        date_input.send_keys(Keys.ENTER)

        self._click(self.RENTAL_DROPDOWN)
        self._click(
            self._with_params(
                self.RENTAL_OPTION, period=customer.rental_period
            )
        )
        self._click(
            self._with_params(
                self.SCOOTER_COLOR_LABEL, color=customer.scooter_color
            )
        )
        self._type(self.COMMENT_INPUT, customer.comment)
        return self

    @allure.step("Нажать «Заказать» и увидеть подтверждение")
    def submit_order(self):
        self._click(self.SUBMIT_BUTTON)
        self._visible(self.CONFIRMATION_TITLE)
        return self

    @allure.step("Подтвердить заказ кнопкой «Да»")
    def confirm_order(self):
        self._click(self.CONFIRM_YES_BUTTON)
        self._visible(self.SUCCESS_TITLE)
        self._attach_screenshot("Заказ успешно оформлен")
        return self

    def get_success_message(self):
        return self._text(self.SUCCESS_TITLE).splitlines()[0].strip()

    def get_order_number(self):
        success_text = self._text(self.SUCCESS_TITLE)
        match = re.search(r"Номер заказа:\s*(\d+)", success_text)
        return match.group(1) if match else ""

    @allure.step("Нажать «Посмотреть статус»")
    def open_order_status(self):
        self._click(self.VIEW_STATUS_BUTTON)

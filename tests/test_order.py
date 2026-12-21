"""Позитивные тесты заказа самоката с разными точками входа и данными."""

import allure
import pytest

from pages.dzen_page import DzenPage
from pages.home_page import HomePage
from pages.order_page import OrderPage
from pages.order_status_page import OrderStatusPage
from test_data import ORDER_CASES


@allure.epic("Яндекс.Самокат")
@allure.feature("Заказ самоката")
class TestOrder:
    @allure.story("Позитивный сценарий заказа")
    @allure.title("Оформление заказа и переходы по логотипам — {case_name}")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.parametrize(
        "entry_point, customer, case_name",
        ORDER_CASES,
    )
    def test_order_scooter_positive_flow(
        self, driver, home_page, entry_point, customer, case_name
    ):
        home_page.start_order(entry_point)
        order_page = OrderPage(driver)
        order_page.wait_until_opened()
        order_page.fill_customer_details(customer)
        order_page.go_to_rental()
        order_page.fill_rental_details(customer)
        order_page.submit_order()
        order_page.confirm_order()

        assert order_page.get_success_message() == "Заказ оформлен"
        assert order_page.get_order_number().isdigit()

        order_page.open_order_status()
        status_page = OrderStatusPage(driver)
        status_page.wait_until_opened()
        status_page.click_samokat_logo()

        home_page = HomePage(driver)
        home_page.wait_until_opened()
        assert home_page.is_opened() is True

        home_page.click_yandex_logo()
        dzen_page = DzenPage(driver)
        actual_url = dzen_page.wait_for_home_page()
        assert actual_url == DzenPage.EXPECTED_URL

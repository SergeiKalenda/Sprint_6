"""Тесты раздела «Вопросы о важном» на главной странице."""

import allure
import pytest

from test_data import FAQ_PARAMS


@allure.epic("Яндекс.Самокат")
@allure.feature("Вопросы о важном")
class TestFaq:
    @allure.story("Раскрытие ответа на вопрос")
    @allure.title("FAQ: {question}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize(
        "faq_index, question, expected_answer",
        FAQ_PARAMS,
    )
    def test_faq_answer_is_displayed(
        self, home_page, faq_index, question, expected_answer
    ):
        actual_answer = home_page.get_faq_answer(faq_index)
        assert actual_answer == expected_answer

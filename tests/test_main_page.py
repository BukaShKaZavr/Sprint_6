import allure
import pytest

from data import answers_data
from url import main_page_url


class TestMainPage:

    @allure.title('Проверка соответствия ответов на вопросы ожидаемым в разделе «Вопросы о важном»')
    @pytest.mark.parametrize('num', [0, 1, 2, 3, 4, 5, 6, 7])
    def test_question_answer(self, num, main_page):
        main_page.go_to_url(main_page_url)
        assert main_page.check_answer(num, answers_data[num])
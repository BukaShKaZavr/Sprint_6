import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Кликаем на вопрос')
    def click_question(self, num):
        formatted_locator_q = self.format_locators(MainPageLocators.question_locator, num)
        self.scroll_to_element(MainPageLocators.question_to_scroll)
        self.click_element(formatted_locator_q)

    @allure.step('Получаем текст ответа')
    def get_answer_text(self, num):
        formatted_locator_a = self.format_locators(MainPageLocators.answer_locator, num)
        return self.get_text(formatted_locator_a)

    @allure.step('Сравниваем текст ответа с ожидаемым')
    def additional_answer_check(self, text, correct_text):
        return text == correct_text

    def check_answer(self, num, correct_text):
        self.click_question(num)
        text = self.get_answer_text(num)
        return self.additional_answer_check(text, correct_text)

    @allure.step('Кликаем на лого Самоката')
    def click_skuter_logo(self):
        self.click_element(MainPageLocators.skuter_logo)
        return self.find_element_with_wait(MainPageLocators.home_title).is_displayed()

    @allure.step('Кликаем на лого Яндекса')
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.yandex_logo)
        self.switch_to_another_window()
        return self.find_element_with_wait(MainPageLocators.dzen_locator).is_displayed()
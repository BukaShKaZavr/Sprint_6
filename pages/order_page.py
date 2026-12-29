import random

import allure

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Заполняяем первую часть заказа')
    def first_part_order(self, data):
        self.click_element(OrderPageLocators.cookies_locator)
        self.add_text(OrderPageLocators.name, data['name'])
        self.add_text(OrderPageLocators.last_name, data['last_name'])
        self.add_text(OrderPageLocators.address, data['address'])
        self.click_element(OrderPageLocators.station)
        self.add_text(OrderPageLocators.station, data['station'])
        self.click_element(OrderPageLocators.station_confirm)
        self.add_text(OrderPageLocators.number, data['number'])
        self.click_element(OrderPageLocators.next_button)

    @allure.step('Заполняяем вторую часть заказа')
    def second_part_order(self, data):
        self.add_text(OrderPageLocators.date, data['date'])
        self.click_element(OrderPageLocators.term)
        random.choice(self.find_few_elements(OrderPageLocators.term_dropdown_options)).click()
        random.choice(self.find_few_elements(OrderPageLocators.colours)).click()
        self.add_text(OrderPageLocators.comment_for_courier, data['comment'])
        self.click_element(OrderPageLocators.order_button)
        self.click_element(OrderPageLocators.confirm_button)

    def set_order(self, data):
        self.first_part_order(data)
        self.second_part_order(data)

    @allure.step('Проверяем окно подтверждения заказа')
    def check_confirmation(self):
        return self.find_element_with_wait(OrderPageLocators.confirmation_field).is_displayed()



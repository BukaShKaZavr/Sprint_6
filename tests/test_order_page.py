import allure
import pytest

from data import order_data_1, order_data_2
from locators.main_page_locators import MainPageLocators
from url import main_page_url


class TestOrderPage:
    @allure.title('Проверка полного пути создания заказа')
    @pytest.mark.parametrize("locator, order_data",
                             [
                                 (MainPageLocators.up_order_button, order_data_1),
                                 (MainPageLocators.down_order_button, order_data_2)
                             ])
    def test_create_order_page(self, order_page, locator, order_data):
        order_page.go_to_url(main_page_url)
        order_page.scroll_to_element(locator)
        order_page.click_element(locator)
        order_page.set_order(order_data)
        assert order_page.check_confirmation()


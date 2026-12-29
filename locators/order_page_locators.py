from selenium.webdriver.common.by import By

class OrderPageLocators:
    cookies_locator = (By.XPATH, '//*[@id="rcc-confirm-button"]')

    name = (By.XPATH, '//*[@placeholder="* Имя"]')
    last_name = (By.XPATH, '//*[@placeholder="* Фамилия"]')
    address = (By.XPATH, '//*[@placeholder="* Адрес: куда привезти заказ"]')
    station = (By.XPATH, '//*[@placeholder="* Станция метро"]')
    station_confirm = (By.XPATH, '//*[@class="select-search__row"][1]')
    number = (By.XPATH, '//*[@placeholder="* Телефон: на него позвонит курьер"]')

    next_button = (By.XPATH, '//*[contains(@class,"Button_Middle__1CSJM")]')

    date = (By.XPATH, '//*[@placeholder="* Когда привезти самокат"]')
    term = (By.XPATH, '//*[@class="Dropdown-arrow"]')
    term_dropdown_options = (By.XPATH, '//*[@class="Dropdown-option"]')
    colours = (By.XPATH, '//*[@class="Checkbox_Input__14A2w"]')
    colour_1 = (By.XPATH, '//*[@id="black"]')
    colour_2 = (By.XPATH, '//*[@id="grey"]')
    comment_for_courier = (By.XPATH, '//*[@placeholder="Комментарий для курьера"]')

    order_button = (By.XPATH, '//*[(contains(@class,"Button_Middle__1CSJM")) and (text() = "Заказать")]')
    confirm_button = (By.XPATH, '//*[(contains(@class,"Button_Middle__1CSJM")) and (text() = "Да")]')
    confirmation_field = (By.XPATH, '//*[@class="Order_Modal__YZ-d3"]')


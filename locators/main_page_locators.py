from selenium.webdriver.common.by import By


class MainPageLocators:

    question_locator = (By.XPATH, '//*[@id="accordion__heading-{}"]')
    answer_locator = (By.XPATH, '//*[@id="accordion__panel-{}"]')
    question_to_scroll = (By.XPATH, '//*[@id="accordion__heading-7"]')
    up_order_button = (By.XPATH, '//*[@class="Button_Button__ra12g"]')
    down_order_button = (By.XPATH, '//*[(contains(@class,"Button_Middle__1CSJM")) and (text() = "Заказать")]')

    skuter_logo = (By.XPATH, '//*[@alt="Scooter"]')
    home_title = (By.XPATH, '//*[@class="Home_Header__iJKdX"]')
    yandex_logo = (By.XPATH, '//*[@alt="Yandex"]')
    dzen_locator = (By.XPATH, '//*[@class="search3__input-wrapper"]')
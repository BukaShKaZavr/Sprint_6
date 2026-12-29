from url import main_page_url


class TestGoToHomePage:

    def test_go_to_home_page(self, main_page):
        main_page.go_to_url(main_page_url)
        assert main_page.click_skuter_logo()
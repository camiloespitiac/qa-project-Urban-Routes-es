
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from helpers import retrive_code
from pages.Urban_Routes_page import UrbanRoutesPage
from data import data





class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):

        options = Options()
        options.set_capability("goog:loggingPrefs",{"performance":"ALL"})
        cls.driver = webdriver.Chrome(service=Service(), options=options)
        cls.driver.get(data.urban_routes_url)
        cls.routes_page = UrbanRoutesPage(cls.driver)


    def test1_set_route(self):


        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test2_comfort_tariff_selection(self):
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        comfort_assert = self.routes_page.get_comfort_icon_assert().text
        assert comfort_assert == 'Comfort'

    def test3_enter_phone_number(self):

        phone_number = data.phone_number
        self.routes_page.click_number_phone_button()
        self.routes_page.set_phone(phone_number)
        assert self.routes_page.get_phone_number() == phone_number
        self.routes_page.click_button_next()
        code = retrive_code.retrieve_phone_code(self.driver)
        self.routes_page.set_code(code)
        self.routes_page.click_accept_button()

    def test4_add_credit_card(self):
        self.routes_page.click_credit_card_button()
        self.routes_page.click_add_credit_card_button()
        card_number = data.card_number
        self.routes_page.set_credit_card_number(card_number)
        card_code = data.card_code
        self.routes_page.set_credit_card_code(card_code)
        self.routes_page.click_add_button()
        self.routes_page.click_close_add_card_button()

    def test5_write_message(self):
        message = data.message_for_driver
        self.routes_page.set_message_field(message)
        assert self.routes_page.get_message() == 'Muéstrame el camino'

    def test6_ask_for_a_blanket_and_tissues(self):
        self.routes_page.click_blanket_and_tissues_button()

    def test7_add_2_ice_cream(self):
        self.routes_page.click_add_ice_cream_button()

    def test8_window_find_taxi_appears(self):
        self.routes_page.click_call_a_taxin_button()
        self.routes_page.get_order_taxi_window()
        assert self.routes_page.get_order_taxi_window().is_displayed()





    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
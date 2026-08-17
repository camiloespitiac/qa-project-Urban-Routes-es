
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, '.button.round')
    comfort_icon = (By.XPATH, '//div[@class="tcard-title" and text()="Comfort"]')
    comfort_icon_assert = (By.CSS_SELECTOR, '.tariff-cards .tcard.active .tcard-title')
    number_phone_button = (By.CSS_SELECTOR, '.np-button')
    field_phone = (By.ID, "phone")
    button_next = (By.CSS_SELECTOR, 'button[type="submit"].button.full')
    field_code = (By.ID, "code")
    Accept_button = (By.XPATH, '//button[@type="submit" and text()="Confirmar"]')
    credit_card_button = (By.CSS_SELECTOR, ".pp-button.filled")
    add_credit_card_button = (By.CSS_SELECTOR, ".pp-row.disabled")
    enter_card_number_field = (By.CSS_SELECTOR, 'input.card-input[placeholder="1234 4321 1408"]')
    enter_card_code_field = (By.CSS_SELECTOR, 'input.card-input[placeholder="12"]')
    add_button = (By.XPATH, '//button[@type="submit" and text()="Agregar"]')
    close_add_card_button = (By.XPATH, '//div[@class="section active" and .//div[@class="head" and text()="Método de pago"]]//button[contains(@class, "section-close")]')
    message_field = (By.ID, "comment")
    blanket_and_tissues_slider = (By.XPATH, '//div[.//div[text()="Manta y pañuelos"]]//span[@class="slider round"]')
    add_ice_cream_button = (By.XPATH, '//div[.//div[text()="Helado"]]//div[@class="counter-plus"]')
    call_a_taxi_button = (By.XPATH, '//button[@type="button" and .//span[text()="Pedir un taxi"]]')
    order_taxi_window = (By.CSS_SELECTOR, '.order-body')


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def set_from(self, from_address):
        self.wait.until(
            EC.presence_of_element_located(self.from_field),
        ).send_keys(from_address)

    def set_to(self, to_address):
        self.wait.until(
            EC.presence_of_element_located(self.to_field),
        ).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def get_request_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.request_taxi_button)
        )

    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()

    def get_comfort_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.comfort_icon)
        )

    def click_comfort_icon(self):
        self.get_comfort_icon().click()

    def get_comfort_icon_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.comfort_icon_assert)
        )

    def get_number_phone_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.number_phone_button)
        )

    def click_number_phone_button(self):
        self.get_number_phone_button().click()


    def set_phone(self, phone):
        self.wait.until(
            EC.visibility_of_element_located(self.field_phone)
        ).send_keys(phone)

    def get_phone_number(self):
        return self.driver.find_element(*self.field_phone).get_property('value')

    def get_button_next(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.button_next)
        )

    def click_button_next(self):
        self.get_button_next().click()


    def set_code(self, code):
        self.wait.until(
            EC.visibility_of_element_located(self.field_code)
        ).send_keys(code)

    def get_accept_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.Accept_button)
        )

    def click_accept_button(self):
        self.get_accept_button().click()

    def get_credit_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.credit_card_button)
        )

    def click_credit_card_button(self):
        self.get_credit_card_button().click()

    def get_add_credit_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_credit_card_button)
        )

    def click_add_credit_card_button(self):
        self.get_add_credit_card_button().click()

    def set_credit_card_number(self, number):
        self.wait.until(
            EC.visibility_of_element_located(self.enter_card_number_field)
        ).send_keys(number)

    def get_credit_card_number(self):
        return self.driver.find_element(*self.enter_card_number_field).get_property('value')

    def set_credit_card_code(self, code):
        self.wait.until(
            EC.visibility_of_element_located(self.enter_card_code_field)
        ).send_keys(code, Keys.TAB)

    def get_credit_card_code(self):
        return self.driver.find_element(*self.enter_card_code_field).get_property('value')

    def get_add_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_button)
        )

    def click_add_button(self):
        self.get_add_button().click()

    def get_close_add_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.close_add_card_button)
        )

    def click_close_add_card_button(self):
        self.get_close_add_card_button().click()

    def set_message_field(self, message):
        self.wait.until(
            EC.visibility_of_element_located(self.message_field)
        ).send_keys(message)

    def get_message(self):
        return self.driver.find_element(*self.message_field).get_property('value')

    def get_blanket_and_tissues_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.blanket_and_tissues_slider)
        )

    def click_blanket_and_tissues_button(self):
        self.get_blanket_and_tissues_button().click()

    def get_add_ice_cream_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_ice_cream_button)
        )

    def click_add_ice_cream_button(self):
        for _ in range(2):
            self.get_add_ice_cream_button().click()

    def get_call_a_taxin_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.call_a_taxi_button)
        )

    def click_call_a_taxin_button(self):
        self.get_call_a_taxin_button().click()

    def get_order_taxi_window(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.order_taxi_window)
        )







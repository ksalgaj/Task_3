from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage 
from locators.locators_account_page import AccountPageLocators 
from constants.urls import Urls
import allure

class AccountPage(BasePage):

    @allure.step('Клик на вкладку Истории заказов')
    def open_order_history(self):
        self.click_with_retry(AccountPageLocators.ORDER_HISTORY)

    @allure.step('Клик на вкладку Выход')
    def logout(self):
        self.click_with_retry(AccountPageLocators.EXIT_BUTTON)

    @allure.step('Проверить,что открыта страница истории заказов')
    def is_order_history_page_open(self):
        self.wait_for_url_contains(Urls.ORDER_HISTORY_PAGE)
        self.find_element(AccountPageLocators.ORDER_HISTORY)
        return self.is_url_contains(Urls.ORDER_HISTORY_PAGE)
    
    @allure.step('Проверить, что открыта страница профиля')
    def is_profile_page_open(self):
        self.find_element(AccountPageLocators.PROFILE)
        self.wait_for_url_contains(Urls.PROFILE_PAGE)
        return self.is_url_contains(Urls.PROFILE_PAGE)
    
    @allure.step('Проверить, что в истории заказов есть хотя бы 1 заказ')
    def is_order_present(self):
        orders = self.find_elements(AccountPageLocators.ORDERS)

        return len(orders) > 0
    
    @allure.step('Проверить наличие заказа с номером')
    def is_order_number_present(self, order_number):

        def check_number(driver):
            elements = driver.find_elements(*AccountPageLocators.ORDER_NUMBERS)
            return any(str(order_number) in el.text for el in elements)

        return WebDriverWait(self.driver, 10).until(check_number)


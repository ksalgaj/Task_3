from locators.locators_header_page import HeaderPageLocators 
from locators.locators_main_page import MainPageLocators
from locators.locators_feed_page import FeedPageLocators
import allure
from pages.base_page import BasePage 


class HeaderPage(BasePage):

    @allure.step('Клик на кнопку Личный Кабинет')
    def click_personal_account(self):
        self.click_with_retry(HeaderPageLocators.PERSONAL_ACCOUNT)

    @allure.step('Клик на вкладку "Конструктор"')
    def click_constructor_tab(self):
        self.click_button(HeaderPageLocators.CONSTRUCTOR)

    @allure.step('Клик на вкладку "Лента заказов"')
    def click_order_feed_tab(self):
        self.click_with_retry(HeaderPageLocators.ORDER_FEED)

    @allure.step('Проверка активности вкладки - Конструктор')
    def is_constructor_tab_active(self):
        section_visible = self.find_element(MainPageLocators.CONSTRUCTION_SECTION)
        is_active = self.find_element(HeaderPageLocators.CONSTRUCTOR_ACTIVE)

        return section_visible and is_active
    
    @allure.step("Проверка активности вкладки - Лента заказов")
    def is_order_feed_tab_active(self):
        section_visible = self.find_element(FeedPageLocators.FEED_SECTION)
        is_active = self.find_element(HeaderPageLocators.ORDER_FEED_ACTIVE)

        return section_visible and is_active
    
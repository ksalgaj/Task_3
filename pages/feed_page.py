import allure
from pages.base_page import BasePage 
from locators.locators_feed_page import FeedPageLocators
import allure


class FeedPage(BasePage):

    @allure.step('Получение номеров в Ленте заказов')
    def get_orders_number(self):
        elementst = self.find_elements(FeedPageLocators.ORDER_NUMBERS_IN_FEED)
        numbers = []

        for el in elementst:
            text = el.text.replace("#", "").strip()

            if text.isdigit():
                numbers.append(int(text))

        return numbers
    
    @allure.step('Получение данных первого заказа в Ленте')
    def get_first_order_number_and_name_and_price(self):
        self.find_element(FeedPageLocators.ORDER_NUMBERS_IN_FEED)

        number_order = self.get_text(FeedPageLocators.FIRST_NUMBER_ORDER_IN_FEED)
        name_order = self.get_text(FeedPageLocators.FIRST_ORDER_NAME_IN_FEED)
        price_order = self.get_text(FeedPageLocators.FIRST_ORDER_PRICE_IN_FEED)

        return number_order, name_order, price_order 
    
    @allure.step('Клик на заказ в Ленте заказов')
    def click_modal_order_box(self):
        self.click_button(FeedPageLocators.OPEN_MODAL_CLICK)

    @allure.step('Получение данных заказа из модального окна')
    def get_modal_order_number_and_name_and_price(self):
        self.find_element(FeedPageLocators.MODAL_ORDER_BOX)

        number_order_in_modal = self.get_text(FeedPageLocators.NUMBER_ORDER_IN_MODAL_ORDER_BOX)
        name_order_in_modal = self.get_text(FeedPageLocators.ORDER_NAME_IN_MODAL_ORDER_BOX)
        price_order_in_modal = self.get_text(FeedPageLocators.ORDER_PRICE_IN_MODAL_ORDER_BOX)

        return number_order_in_modal, name_order_in_modal, price_order_in_modal
            
    @allure.step('Получение каунтера "Выполнено за все время"')
    def get_counter_completed_for_all_time(self):
        return int(self.get_text(FeedPageLocators.COUNTER_COMPLETED_FOR_ALL_TIME))
    
    @allure.step('Получение каунтера "Выполнено за сегодня"')
    def get_counter_completed_today(self):
        return int(self.get_text(FeedPageLocators.COUNTER_COMPLETED_TODAY))
    
    @allure.step('Получение списка заказов "В работе"')
    def get_orders_in_progress(self):
        elements = self.find_elements(FeedPageLocators.LIST_IN_PROGRESS)
        numbers = []

        for el in elements:
            digits = ''.join(filter(str.isdigit, el.text))

            if digits:
                numbers.append(int(digits))

        return numbers
    
    @allure.step('Ожидание обновления каунтера "Выполнено за все время"')
    def wait_until_counter_for_all_time(self, pervious_value: int):
        return self.wait_until_value_changes(FeedPageLocators.COUNTER_COMPLETED_FOR_ALL_TIME, pervious_value)

    @allure.step('Ожидание обновления каунтера "Выполнено за сегодня"')
    def wait_until_counter_today(self, pervious_value: int):
        return self.wait_until_value_changes(FeedPageLocators.COUNTER_COMPLETED_TODAY, pervious_value)

    @allure.step('Ожидание обновления Ленты заказов')
    def wait_for_feed_update(self, order_number=None, previous_value=None):

        self.find_elements(FeedPageLocators.ORDERS_IN_PROGRESS)

        def condition(driver):

            if order_number is not None:
                if order_number in self.get_orders_in_progress():
                    return True

            if previous_value is not None:
                current_value = len(self.get_orders_in_progress())
                if current_value != previous_value:
                    return True

            return False

        return self.wait_until(condition)

    

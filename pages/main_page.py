import allure
from pages.base_page import BasePage 
from locators.locators_main_page import MainPageLocators

class MainPage(BasePage):

    @allure.step('Получить название ингредиента')
    def get_name_ingredient(self):
        return self.get_text(MainPageLocators.INGREDIENT_NAME_BUN)

    @allure.step('Клик по ингредиенту')
    def click_button_on_ingredient(self):
        self.click_button(MainPageLocators.INGREDIENT_BUN)

    @allure.step('Проверка открытия модального окна ингредиента')
    def is_open_modal_ingredient(self):
        return self.find_element(MainPageLocators.MODAL_INGREDIENT_HEADER)

    @allure.step('Получить заголовок модального окна ингредиента')
    def get_modal_title(self):
        return self.get_text(MainPageLocators.MODAL_TITLE)
    
    @allure.step('Закрыть модальное окно ингредиента')
    def click_close_modal_ingredient(self):
        self.click_button(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step('Проверка закрытия модального окна ингредиента')
    def is_close_modal_ingredient(self):
        return self.invisibility_of_element(MainPageLocators.MODAL_INGREDIENT)
        
    @allure.step('Добавить ингредиент в конструктор')
    def add_ingredient_to_constructor(self, ingredient_locator):
        self.drag_and_drop(ingredient_locator, MainPageLocators.CONSTRUCTION_BASKET)

    @allure.step('Получить счетчик ингредиента')
    def get_counter_for_ingredient(self, counter_locator):
       return self.get_text(counter_locator) 
    
    @allure.step('Добавить стандартный набор ингредиентов')
    def add_default_ingredients(self):
        self.add_ingredient_to_constructor(MainPageLocators.INGREDIENT_BUN)
        self.add_ingredient_to_constructor(MainPageLocators.INGREDIENT_SAUCE)
        self.add_ingredient_to_constructor(MainPageLocators.INGREDIENT_TOPPING)

    @allure.step('Клик на кнопку Оформить заказ')
    def click_create_order_button(self):
        self.click_button(MainPageLocators.CREATE_ORDER_BUTTON)

    @allure.step('Получить номер заказа из модального окна')
    def get_order_number(self):
        self.wait_for_order_number_ready()
        return int(self.get_text(MainPageLocators.NUMBER_ORDER_IN_MODAL))
    
    @allure.step('Подтвердить создание заказа')
    def submit_order(self):
        return self.get_order_number()

    @allure.step('Проверка открытия модального окна заказа')
    def is_order_modal_open(self):
        self.find_element(MainPageLocators.MODAL_CONTAINER)

    @allure.step('')
    def wait_for_order_number_ready(self):
        self.wait_until(
            lambda driver: (
                driver.find_element(*MainPageLocators.NUMBER_ORDER_IN_MODAL).text.isdigit()
                and
                driver.find_element(*MainPageLocators.NUMBER_ORDER_IN_MODAL).text != '9999'
            )

        )

    @allure.step('Закрыть модальное окно заказа')
    def click_close_modal_container_button(self):
        self.click_with_retry(MainPageLocators.CLOSE_MODAL_CONTAINER_CLOSE)

    @allure.step('Создать заказ с ингредиентами')
    def create_order_with_ingerients_and_close_modal(self):

        self.add_default_ingredients()
        self.click_create_order_button()
        order_number = self.submit_order()
        self.click_close_modal_container_button()
        return order_number


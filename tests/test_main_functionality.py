from selenium.webdriver.remote.webdriver import WebDriver
from pages.main_page import MainPage
from pages.main_page import BasePage
from pages.login_page import LoginPage
from pages.feed_page import FeedPage
from pages.header_page import HeaderPage
import allure
from locators.locators_main_page import MainPageLocators
import pytest


class TestNavigation:

    @allure.title('Переход в раздел Конструктор')
    def test_constructor_tab_switches_to_constructor_section(self, driver: WebDriver):
        base_page = BasePage(driver) 
        header_page = HeaderPage(driver)

        base_page.open_main_page()
        header_page.click_order_feed_tab()
        header_page.click_constructor_tab()

        assert header_page.is_constructor_tab_active()

    @allure.title('Переход в раздел Лента заказов')
    def test_order_feed_tab_switches_to_feed_page(self, driver: WebDriver):
        base_page = BasePage(driver) 
        header_page = HeaderPage(driver)

        base_page.open_main_page()

        header_page.click_order_feed_tab()

        assert header_page.is_order_feed_tab_active()


class TestIngredientModal:
    
    @allure.title('Открытие модального окна ингредиента по клику на него')
    def test_igredient_modal_open_on_ingredient_click(self, driver: WebDriver):
        main_page = MainPage(driver)

        main_page.open_main_page()

        name_ingredient = main_page.get_name_ingredient()

        main_page.click_button_on_ingredient()

        modal_title_ingredient = main_page.get_modal_title()

        assert main_page.is_open_modal_ingredient()

        assert name_ingredient == modal_title_ingredient


    @allure.title('Закрытие модального окна ингредиента')
    def test_igredient_modal_close_on_cross_click(self, driver: WebDriver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_button_on_ingredient()
        main_page.is_open_modal_ingredient()

        main_page.click_close_modal_ingredient()

        assert main_page.is_close_modal_ingredient()

class TestConstructor:
    
    @allure.title('Добавление ингредиентов увеличивает счетчик')
    @pytest.mark.parametrize(
            "ingredient_locator, counter_locator, expected_count",
            [
                (MainPageLocators.INGREDIENT_BUN, MainPageLocators.COUNTER_INGREDIENT_BUN, '2'),
                (MainPageLocators.INGREDIENT_SAUCE, MainPageLocators.COUNTER_INGREDIENT_SAUCE, '1')
            ]
    )
    def test_add_igredient_to_counter(self, driver: WebDriver, ingredient_locator, counter_locator, expected_count):
        main_page = MainPage(driver)

        main_page.open_main_page()

        main_page.add_ingredient_to_constructor(ingredient_locator)

        counter = main_page.get_counter_for_ingredient(counter_locator)

        assert counter == expected_count


class TestOrderCreation:
    
    @allure.title('Создание заказа с авторизацией')
    def test_order_creation_success_with_login(self, driver: WebDriver, test_user_api):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        feed_page = FeedPage(driver)
        header_page = HeaderPage(driver)

        main_page.open_main_page()
        header_page.click_personal_account()
        login_page.login(
            email=test_user_api["email"], 
            password=test_user_api["password"]
        )

        main_page.add_default_ingredients()
        main_page.click_create_order_button()

        order_number =  main_page.submit_order()

        assert order_number is not None

        main_page.click_close_modal_container_button()

        header_page.click_order_feed_tab()

        assert order_number in feed_page.get_orders_number()



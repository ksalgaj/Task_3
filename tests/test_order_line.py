from selenium.webdriver.remote.webdriver import WebDriver
from pages.main_page import MainPage
from pages.main_page import BasePage
from pages.login_page import LoginPage
from pages.feed_page import FeedPage
from pages.account_page import AccountPage
from pages.header_page import HeaderPage
import allure

class TestOrdersLine:

    @allure.title('Появление всплывающего окна с деталями заказа при клике на заказ в Ленте заказов')
    def test_order_modal_open_on_ingredient_click(self, driver: WebDriver):

        base_page = BasePage(driver)
        feed_page = FeedPage(driver)
        header_page = HeaderPage(driver)

        base_page.open_main_page()
        header_page.click_order_feed_tab()

        feed_order = feed_page.get_first_order_number_and_name_and_price()

        feed_page.click_modal_order_box()

        modal_order = feed_page.get_modal_order_number_and_name_and_price()

        assert feed_order == modal_order


    @allure.title('Заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»')
    def test_order_from_order_history_is_displayed_in_order_feed(self, driver: WebDriver, test_user_with_order_api):

        base_page = BasePage(driver)
        login_page = LoginPage(driver)
        account_page = AccountPage(driver)
        feed_page = FeedPage(driver)
        header_page = HeaderPage(driver)

        base_page.open_main_page()

        header_page.click_personal_account()

        login_page.login(test_user_with_order_api["email"], test_user_with_order_api["password"])

        header_page.click_personal_account()

        account_page.open_order_history()

        order_number = test_user_with_order_api["order_number"]

        header_page.click_order_feed_tab()

        feed_number = feed_page.get_orders_number()

        assert order_number in feed_number


    @allure.title('Счётчик "Выполнено за всё время" при создании нового заказа увеличивается')
    def test_counter_completed_for_all_time_increases(self, driver: WebDriver, test_user_api):

        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        feed_page = FeedPage(driver)
        header_page = HeaderPage(driver)

        login_page.open_main_page()
        header_page.click_order_feed_tab()

        before_counter = feed_page.get_counter_completed_for_all_time()

        header_page.click_personal_account()

        login_page.login(test_user_api["email"], test_user_api["password"])

        main_page.create_order_with_ingerients_and_close_modal()

        header_page.click_order_feed_tab()

        feed_page.wait_until_counter_for_all_time(before_counter)

        after_counter = feed_page.get_counter_completed_for_all_time()

        assert after_counter == before_counter + 1


    @allure.title('Счётчик "Выполнено за сегодня" при создании нового заказа увеличивается')
    def test_counter_completed_today_increases(self, driver: WebDriver, test_user_api):

        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        feed_page = FeedPage(driver)
        header_page = HeaderPage(driver)

        main_page.open_main_page()
        header_page.click_order_feed_tab()

        before_counter = feed_page.get_counter_completed_today()

        header_page.click_personal_account()

        login_page.login(test_user_api["email"], test_user_api["password"])

        main_page.create_order_with_ingerients_and_close_modal()

        header_page.click_order_feed_tab()

        feed_page.wait_until_counter_today(before_counter)

        after_counter = feed_page.get_counter_completed_today()

        assert after_counter == before_counter + 1

    @allure.title('Заказ оформлен, его номер появляется в разделе "В работе"')
    def test_created_order_counter_in_progress(self, driver: WebDriver, test_user_api):

        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        feed_page = FeedPage(driver)
        header_page = HeaderPage(driver)

        main_page.open_main_page()
        header_page.click_personal_account()

        login_page.login(test_user_api["email"], test_user_api["password"])

        header_page.click_order_feed_tab()
        pervious = len(feed_page.get_orders_in_progress())

        header_page.click_constructor_tab()

        order_number = main_page.create_order_with_ingerients_and_close_modal()

        header_page.click_order_feed_tab()

        feed_page.wait_for_feed_update(order_number=order_number, previous_value=pervious)

        after_order_number = feed_page.get_orders_in_progress()

        assert order_number in after_order_number


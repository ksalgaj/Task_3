from selenium.webdriver.remote.webdriver import WebDriver
from pages.main_page import BasePage
from pages.login_page import LoginPage
from pages.account_page import AccountPage
from pages.header_page import HeaderPage
import allure


class TestProfileNavigation():

    @allure.title('Переход по клику на «Личный кабинет»')
    def test_navigation_to_account_page(self, driver: WebDriver, test_user_with_order_api):

        base_page = BasePage(driver) 
        login_page = LoginPage(driver)
        account_page = AccountPage(driver)
        header_page = HeaderPage(driver)
   
        base_page.open_main_page()

        header_page.click_personal_account()

        login_page.login(test_user_with_order_api["email"], test_user_with_order_api["password"])

        header_page.click_personal_account()

        assert account_page.is_profile_page_open()


    @allure.title('Переход в раздел «История заказов»')
    def test_order_history_shows(self, driver: WebDriver, test_user_with_order_api):
        login_page = LoginPage(driver)
        account_page = AccountPage(driver)
        header_page = HeaderPage(driver)
        base_page = BasePage(driver) 

        base_page.open_main_page()

        header_page.click_personal_account()

        login_page.login(test_user_with_order_api["email"], test_user_with_order_api["password"])

        header_page.click_personal_account()

        account_page.open_order_history()

        assert account_page.is_order_history_page_open()
        assert account_page.is_order_present()

        order_number = test_user_with_order_api["order_number"]

        assert account_page.is_order_number_present(order_number)


    @allure.title('Выход из аккаунта по кнопке "Выход"')    
    def test_logout_from_account(self, driver, test_user_api):
        login_page = LoginPage(driver)
        account_page = AccountPage(driver)
        header_page = HeaderPage(driver)
        base_page = BasePage(driver) 

        base_page.open_main_page()

        header_page.click_personal_account()

        login_page.login(test_user_api["email"], test_user_api["password"])

        header_page.click_personal_account()

        account_page.logout()

        assert login_page.is_login_page_opened()


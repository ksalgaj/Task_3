import allure
from selenium.webdriver.remote.webdriver import WebDriver
from pages.main_page import BasePage
from pages.login_page import LoginPage
from pages.header_page import HeaderPage
from test_data import email, password


class TestRecoveryPassword():
    
    @allure.title('Успешный переход на страницу восстановления пароля по кнопке «Восстановить пароль»')
    def test_user_can_navigate_to_password_recovery_page(self, driver: WebDriver):

        base_page = BasePage(driver)    
        header_page = HeaderPage(driver)

        base_page.open_main_page()
        header_page.click_personal_account()
        
        login_page = LoginPage(driver)

        login_page.click_forgot_password()

        assert login_page.is_forgot_password_page_opened()

    
    @allure.title('Успешный переход на страницу восстановления пароля по кнопке «Восстановить пароль»')
    def test_user_can_submit_email_for_password_recovery(self, driver: WebDriver):

        base_page = BasePage(driver)    
        base_page.open_main_page()
        header_page = HeaderPage(driver)
        header_page.click_personal_account()
        login_page = LoginPage(driver)
        login_page.click_forgot_password()

        login_page.set_email(email)
        login_page.click_restore_button()

        assert login_page.is_reset_password_page_opened()

    
    @allure.title('Активация поля "Пароль" при клике по кнопке "Показать"/"Скрыть пароль"')
    def test_click_password_visibility_button_activates_field(self, driver: WebDriver):

        base_page = BasePage(driver)    
        base_page.open_main_page()
        header_page = HeaderPage(driver)
        header_page.click_personal_account()
        login_page = LoginPage(driver)
        login_page.click_forgot_password()
        login_page.set_email(email)
        login_page.click_restore_button()

        login_page.set_restore_password(password)

        not_text_type = login_page.get_element_type()

        login_page.click_password_visibility_button()

        text_type = login_page.get_element_type()

        assert not_text_type == 'password'
        assert text_type == 'text'
        assert login_page.password_field_active()


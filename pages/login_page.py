import allure
from pages.base_page import BasePage 
from locators.locators_login_page import LoginPageLocators
from constants.urls import Urls

class LoginPage(BasePage):

    @allure.step('Клик на Забыли пароль')
    def click_forgot_password(self):
        self.click_button(LoginPageLocators.FORGOT_PASSWORD)

    @allure.step('Ввести email')
    def set_email(self, email):
        self.send_keys_to_element(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step('Клик на кнопку Восстановить')
    def click_restore_button(self):
        self.click_button(LoginPageLocators.RESTORE_BUTTON)

    @allure.step('Ввести новый пароль для восстановления')
    def set_restore_password(self, password):
        self.send_keys_to_element(LoginPageLocators.RESTORE_PASSWORD_INPUT, password)

    @allure.step('Проверить отображение видимости кнопки восстановления пароля')
    def click_password_visibility_button(self):
        #self.find_element(LoginPageLocators.PASSWORD_VISIBILITY_BUTTON)
        self.click_button(LoginPageLocators.PASSWORD_VISIBILITY_BUTTON)

    @allure.step('Проверка активности поля пароль')
    def password_field_active(self):
        element = self.find_element(LoginPageLocators.HIGHLIGHTING_PASSWORD)
        return "input_status_active" in element.get_attribute("class")

    @allure.step('Получить тип поля ввода восстановления пароля')
    def get_element_type(self):
        return self.get_element(LoginPageLocators.RESTORE_PASSWORD_INPUT) 
    
    @allure.step('Проверка открытия страницы логина')
    def is_login_page_opened(self):
        self.wait_for_url_contains(Urls.LOGIN_PAGE)
        self.find_element(LoginPageLocators.EMAIL_INPUT)
        return self.is_url_contains(Urls.LOGIN_PAGE)
    
    @allure.step('Проверка открытия страницы восстановления пароля')
    def is_forgot_password_page_opened(self):
        self.wait_for_url_contains(Urls.FORGOT_PASSWORD_PAGE)
        return self.is_url_contains(Urls.FORGOT_PASSWORD_PAGE)
    
    @allure.step('Проверка открытия страницы сброса пароля')
    def is_reset_password_page_opened(self):
        self.wait_for_url_contains(Urls.RESET_PASSWORD_PAGE)
        return self.is_url_contains(Urls.RESET_PASSWORD_PAGE)
    
    @allure.step('Ввести пароль')
    def set_password(self, password):
        self.send_keys_to_element(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step('Клик на кнопку Войти')
    def click_login_button(self):
        self.click_button(LoginPageLocators.LOGIN_BATTON)

    @allure.step('Авторизация пользователя')
    def login(self, email, password):
        self.set_email(email)
        self.set_password(password)
        self.click_login_button()

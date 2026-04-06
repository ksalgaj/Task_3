from selenium.webdriver.common.by import By

class LoginPageLocators:

    EMAIL_INPUT = [By.XPATH, "//input[contains(@name, 'name')]"]

    PASSWORD_INPUT = [By.XPATH, "//input[contains(@name, 'Пароль')]"]

    LOGIN_BATTON = [By.XPATH, "//button[contains(text(), 'Войти')]"]

    FORGOT_PASSWORD = [By.XPATH, "//a[contains(text(), 'Восстановить пароль')]"]

    ############# /forgot-password

    RESTORE_BUTTON = [By.XPATH, "//button[text()='Восстановить']"]

    ########## reset-password

    RESTORE_PASSWORD_INPUT = [By.XPATH, "//input[contains(@name, 'Введите новый пароль')]"]

    PASSWORD_VISIBILITY_BUTTON = [By.XPATH, "//div[contains(@class,'input__icon-action')]"]

    HIGHLIGHTING_PASSWORD = [By.XPATH, "//div[contains(@class,'input_status_active')]"]
    


from selenium.webdriver.common.by import By

class AccountPageLocators:

    ORDER_HISTORY = [By.XPATH, "//a[text()='История заказов']"]

    PROFILE = [By.XPATH, "//a[text()='Профиль']"]

    ORDERS = [By.CSS_SELECTOR, "li[class*='OrderHistory_listItem']"]

    ORDER_NUMBERS = [By.CSS_SELECTOR, "p.text_type_digits-default"]

    EXIT_BUTTON = [By.XPATH, "//button[text()='Выход']"]
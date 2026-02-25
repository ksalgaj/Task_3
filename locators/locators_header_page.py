from selenium.webdriver.common.by import By

class HeaderPageLocators:

    CONSTRUCTOR = [By.XPATH, "//li//p[contains(@class, 'AppHeader_header') and contains(text(), 'Конструктор')]"]

    CONSTRUCTOR_ACTIVE = [By.XPATH, "//li/a[contains(@class, 'link_active')]//p[contains(@class, 'AppHeader_header') and contains(text(), 'Конструктор')]"]

    ORDER_FEED = [By.XPATH, "//li//p[contains(@class, 'AppHeader_header') and contains(text(), 'Лента Заказов')]"]

    ORDER_FEED_ACTIVE = [By.XPATH, "//li/a[contains(@class, 'link_active')]//p[contains(@class, 'AppHeader_header') and contains(text(), 'Лента Заказов')]"]

    PERSONAL_ACCOUNT = [By.XPATH, "//a[p[text()='Личный Кабинет']]"]

    OVERLAY = [By.CSS_SELECTOR, "div[@class*='Modal_modal_overlay']"]

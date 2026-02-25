from selenium.webdriver.common.by import By

class MainPageLocators:

    LOGIN_IN_ACCOUNT_BUTTON = [By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]"]

    CREATE_ORDER_BUTTON = [By.XPATH, "//button[text()='Оформить заказ']"]  

    CONSTRUCTION_SECTION = [By.XPATH, "//h1[text()='Соберите бургер']"]

    INGREDIENT_BUN = [By.XPATH, "//img[@alt='Краторная булка N-200i']"]
    INGREDIENT_NAME_BUN = [By.XPATH, "//p[contains(@class, 'BurgerIngredient_ingredient__text__yp3dH') and contains(text(), 'Краторная')]"]
    COUNTER_INGREDIENT_BUN = [By.XPATH, "(//ul[contains(@class,'BurgerIngredients_ingredients')]//div[contains(@class, 'counter')])[2]"]

    COUNTER_INGREDIENT = [By.XPATH, "//ul[contains(@class,'BurgerIngredients_ingredients')]//div[contains(@class, 'counter')]"]

    INGREDIENT_SAUCE = [By.XPATH, "(//a[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8'])[5]"] # Соус традиционный галактический
    COUNTER_INGREDIENT_SAUCE = [By.XPATH, "(//ul[contains(@class,'BurgerIngredients_ingredients')]//div[contains(@class, 'counter')])[5]"]
    
    INGREDIENT_TOPPING = [By.XPATH, "(//a[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8'])[10]"] # Филе Люминесцентного тетраодонтимформа
    COUNTER_INGREDIENT_TOPPING = [By.XPATH, "(//ul[contains(@class,'BurgerIngredients_ingredients')]//div[contains(@class, 'counter')])[10]"]

    MODAL_INGREDIENT = [By.CSS_SELECTOR, 'Modal_modal__contentBox__sCy8X.pt-10.pb-15']
    MODAL_INGREDIENT_HEADER = [By.XPATH, "//h2[text()='Детали ингредиента']"]
    MODAL_TITLE = [By.XPATH, "//p[contains(@class, 'text_type_main-medium mb-8')]"]
    CLOSE_MODAL_BUTTON = [By.XPATH, "(//button[contains(@class, 'Modal_modal__close__TnseK')])[1]"]

    CONSTRUCTION_BASKET = [By.CLASS_NAME, 'BurgerConstructor_basket__list__l9dp_']

    MODAL_CONTAINER = [By.CSS_SELECTOR, "Modal_modal__contentBox__sCy8X pt-30 pb-30"]
    NUMBER_ORDER_IN_MODAL = [By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shadow__3ikwq')]"]
    CLOSE_MODAL_CONTAINER_CLOSE = [By.XPATH, "(//button[contains(@class, 'Modal_modal__close__TnseK')])[1]"]




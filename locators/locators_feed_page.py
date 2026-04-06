from selenium.webdriver.common.by import By

class FeedPageLocators:
    
    FEED_SECTION = [By.XPATH, "//h1[text()='Лента заказов']"]

    ORDER_NUMBERS_IN_FEED = [By.XPATH, "//p[@class='text text_type_digits-default']"]

    FIRST_NUMBER_ORDER_IN_FEED = [By.XPATH, "(//p[@class='text text_type_digits-default'])[1]"]

    FIRST_ORDER_NAME_IN_FEED = [By.XPATH, "(//h2[@class='text text_type_main-medium mb-2'])[1]"]

    FIRST_ORDER_PRICE_IN_FEED = [By.XPATH, "(//p[@class='text text_type_digits-default mr-2'])[1]"]

    OPEN_MODAL_CLICK = [By.XPATH, "(//li[@class='OrderHistory_listItem__2x95r mb-6'])[1]"]

    MODAL_ORDER_BOX = [By.XPATH, "//div[@class='Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10']"]

    NUMBER_ORDER_IN_MODAL_ORDER_BOX = [By.XPATH, "//p[@class='text text_type_digits-default mb-10 mt-5']"]
    
    ORDER_NAME_IN_MODAL_ORDER_BOX = [By.XPATH, "//h2[@class='text text_type_main-medium mb-2']"]

    ORDER_PRICE_IN_MODAL_ORDER_BOX = [By.XPATH, "//p[@class='text text_type_digits-default mr-2']"]

    COUNTER_COMPLETED_FOR_ALL_TIME = [By.XPATH, "//div[@class='undefined mb-15']/p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']"]

    COUNTER_COMPLETED_TODAY = [By.XPATH, "//div/p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']"]

    ORDERS_IN_PROGRESS = [By.XPATH, "//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']/li[@class='text text_type_digits-default mb-2']"]

    LIST_IN_PROGRESS = [By.XPATH, "//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']"]




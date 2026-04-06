from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.action_chains import ActionChains
from constants.urls import Urls
import allure
from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException, TimeoutException


class BasePage():

    def __init__(self, driver: WebDriver):
        self.driver = driver

    @allure.step("Открываем главную страницу")
    def open_main_page(self):
        self.driver.get(Urls.MAIN_PAGE)

    def find_element(self, locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))
    
    def find_elements(self, locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.presence_of_all_elements_located(locator))

    def visibility_of_element(self,locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))

    def invisibility_of_element(self,locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.invisibility_of_element_located(locator))
    
    def wait_until(self, conditions):
        return WebDriverWait(self.driver, 10).until(conditions)
    
    def wait_until_value_changes(self, locator, pervious_value: int):
        return self.wait_until(
            lambda driver: int(self.get_text(locator)) > pervious_value
        )

    def click_button(self, locator):
        element = WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(locator))
        element.click()
    
    def scroll_and_click_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()
 
    @allure.step("Надёжный клик по элементу с retry")
    def click_with_retry(self, locator):
        
        def _attempt(driver):
            try:
                driver.find_element(*locator)
                self.click_button(locator)
                return True
            except (ElementClickInterceptedException, StaleElementReferenceException):
                return False
            
        try:
            return WebDriverWait(self.driver, 10, poll_frequency=0.2).until(_attempt)

        except TimeoutException:
            element = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].click();", element)
            return element
        
    @allure.step('Проверка открытия страницы')
    def is_url_contains(self, text: str) -> bool:
        return text in self.driver.current_url   

    def get_text(self, locator):
        return self.find_element(locator).text
    
    def get_element(self, locator):
        element = self.find_element(locator)
        return element.get_attribute('type')
    
    def send_keys_to_element(self, locator, text):
        element = self.find_element(locator)
        element.send_keys(text)
    
    def wait_for_url_contains(self, url):
        return WebDriverWait(self.driver, 10).until(expected_conditions.url_contains(url))

    @allure.step("Перетащить элемент")
    def drag_and_drop(self, locator1, locator2):
        source_element = self.find_element(locator1)
        target_element = self.find_element(locator2)

        if getattr(self.driver, "name", "").lower() == "firefox":
            self.driver.execute_script(
                """
                function createEvent(type) {
                    var event = document.createEvent('CustomEvent');
                    event.initCustomEvent(type, true, true, null);
                    event.dataTransfer = {
                        data: {},
                        setData: function(key, value) { this.data[key] = value; },
                        getData: function(key) { return this.data[key]; }
                    };
                    return event;
                }
                function dispatchEvent(element, event, transferData) {
                    if (transferData !== undefined) {
                        event.dataTransfer = transferData;
                    }
                    if (element.dispatchEvent) {
                        element.dispatchEvent(event);
                    } else if (element.fireEvent) {
                        element.fireEvent('on' + event.type, event);
                    }
                }

                var source = arguments[0];
                var target = arguments[1];
                var dragStartEvent = createEvent('dragstart');
                dispatchEvent(source, dragStartEvent);
                var dropEvent = createEvent('drop');
                dispatchEvent(target, dropEvent, dragStartEvent.dataTransfer);
                var dragEndEvent = createEvent('dragend');
                dispatchEvent(source, dragEndEvent, dragStartEvent.dataTransfer);
                """,
                source_element,
                target_element,
            )
        else:
            actions = ActionChains(self.driver)
            actions.drag_and_drop(source_element, target_element).perform()


import pytest
import allure
from selenium import webdriver
from api_client.client import APIClient
from helpers import generate_unique_user
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from test_data import VALID_INGREDIENTS
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.account_page import AccountPage

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):

    if request.param == "chrome":
        driver = webdriver.Chrome()

    elif request.param == "firefox":
        driver = webdriver.Firefox()

    yield driver 

    driver.quit()


@pytest.fixture()
def test_user_api():
    api = APIClient()
    user_data = generate_unique_user()

    api.create_user({
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"]
    })

    login_response = api.login_user({
        "email": user_data["email"],
        "password": user_data["password"]
    })
    
    token = login_response.json()["accessToken"]

    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "token": token
    }

    api.delete_user(token)


@pytest.fixture()
def test_user_with_order_api(test_user_api):
    api = APIClient()

    token = test_user_api["token"]

    response = api.create_order(
        access_token=token,
        payload=VALID_INGREDIENTS
        )
    
    order_number = response.json()["order"]["number"]
    
    yield {
        **test_user_api,
        "order_number": order_number
    }



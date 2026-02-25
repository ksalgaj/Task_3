import requests
import allure
from constants.urls import Urls


class APIClient:

    @allure.step("Создание пользователя")
    def create_user(self, payload):
        return requests.post(f"{Urls.MAIN_PAGE}/api/auth/register", data=payload)
    
    @allure.step("Авторизация пользователя")
    def login_user(self, payload):
        return requests.post(f"{Urls.MAIN_PAGE}/api/auth/login", data=payload)
    
    @allure.step("Удаление пользователя")
    def delete_user(self, access_token: str):
        headers = {
            "Authorization": access_token
        }

        return requests.delete(f"{Urls.MAIN_PAGE}/api/auth/user", headers=headers)
    
    @allure.step("Создание заказа")
    def create_order(self, access_token: str, payload):
        headers = {}
        if access_token:
            headers["Authorization"] = access_token

        return requests.post(f"{Urls.MAIN_PAGE}/api/orders", headers=headers, json=payload)
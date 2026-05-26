import requests
import allure
from constants import Api, Headers, Key


class ApiClient:

    @staticmethod
    @allure.step('Регистрация пользователя')
    def register(email, password, name):
        payload = {
            Key.EMAIL: email,
            Key.PASSWORD: password,
            Key.NAME: name
        }
        response = requests.post(Api.AUTH_REGISTER, json=payload, headers=Headers.JSON)
        return response
    
    @staticmethod
    @allure.step('Авторизация пользователя')
    def login(email, password):
        payload = {
            Key.EMAIL: email,
            Key.PASSWORD: password
        }
        response = requests.post(Api.AUTH_LOGIN, json=payload, headers=Headers.JSON)
        return response
    
    @staticmethod
    @allure.step('Получение данных  пользователя')
    def get_user(access_token):
        headers = {"Authorization": access_token, **Headers.JSON}
        response = requests.get(Api.AUTH_USER, headers=headers)
        return response
    
    @staticmethod
    @allure.step('Обновление данных пользователя')
    def update_user(access_token, email=None, password=None, name=None):
        payload = {}
        headers = {"Authorization": access_token, **Headers.JSON}
        if email:
            payload[Key.EMAIL] = email
        if password:
            payload[Key.PASSWORD] = password
        if name:
            payload[Key.NAME] = name
        response = requests.patch(Api.AUTH_USER, json=payload, headers=headers)
        return response
    
    @staticmethod
    @allure.step('Создание заказа')
    def create_order(access_token, ingredients):
        payload = {
            Key.INGREDIENTS: ingredients
        }
        headers = {"Authorization": access_token, **Headers.JSON}
        response = requests.post(Api.ORDERS_CREATE, json=payload, headers=headers)
        return response
    
    @staticmethod
    @allure.step('Получение заказов пользователя')
    def get_orders(access_token):
        headeers = {'Authorization': access_token, **Headers.JSON}
        response = requests.get(Api.ORDERS_CREATE, headers=headeers)
        return response   

    @staticmethod
    @allure.step('Удаление пользователя')
    def delete_user(access_token):
        headers = {"Authorization": access_token, **Headers.JSON}
        response = requests.delete(Api.AUTH_USER, headers=headers)
        return response
    
    @staticmethod
    @allure.step('Получить токен')
    def get_token(email, password):
        response = ApiClient.login(email, password)
        if response.status_code == 200:
            return response.json().get(Key.TOKEN)
        return None
    
import allure 
import pytest
from helpers import ApiClient
from constants import Key, Error
from utils import data 


class TestOrders:
    @allure.title('Создание заказа с авторизацией')
    def test_create_order_authorized(self, registered_user):
        response = ApiClient.create_order(registered_user[Key.TOKEN], data.VALID_INGREDIENTS)
        response_json = response.json()
        assert response.status_code == 200, (
            'Статус-код создания заказа неверный. '
            f'Ожидался: 200, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is True, (
            'Флаг успеха отсутствует или неверен. '
            f'Ожидалось: True, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert Key.ORDER in response_json, (
            f'В ответе отсутствует ключ {Key.ORDER} с данными заказа.'
        )

    @allure.title('Создание заказа без авторизации')
    def test_create_order_unauthorized(self):
        response = ApiClient.create_order(None, data.VALID_INGREDIENTS)
        response_json = response.json()
        assert response.status_code == 200, (
            'Статус-код создания заказа без авторизации неверный. '
            f'Ожидался: 200, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is True, (
            'Флаг успеха отсутствует или неверен. '
            f'Ожидалось: True, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert Key.ORDER in response_json, (
            f'В ответе отсутствует ключ {Key.ORDER} с данными заказа.'
        )
    
    @allure.title('Создание заказа с пустым списком ингредиентов')
    def test_create_order_empty_ingredients(self):
        response = ApiClient.create_order(None, data.EMPTY)
        response_json = response.json()
        assert response.status_code == 400, (
            'Статус-код создания заказа без ингредиентов неверный. '
            f'Ожидался: 400, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is False, (
            f'Ожидалось: False, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert response_json.get(Key.MESSAGE) == Error.INGREDIENT_ERROR, (
            'Текст ошибки не соответствует ожидаемому. '
            f'Ожидалось: "{Error.INGREDIENT_ERROR}", получено: "{response_json.get(Key.MESSAGE)}"'
        )

    @allure.title('Создание заказа с неверным хешем ингредиента')
    def test_create_order_invalid_hash(self):
        response = ApiClient.create_order(None, data.INVALID_INGREDIENT)
        assert response.status_code == 500, (
            'Неверный статус-код создания заказа с невалидным хешем ингредиента. '
            f'Ожидался: 500, получен: {response.status_code}'
        )
        assert Error.INTERNAL_SERVER_ERROR in response.text, (
            'Текст ошибки не соответствует ожидаемому.'
        )

    @allure.title('Получение заказов пользователя с авторизацией')
    def test_get_orders_authorized(self, registered_user):
        response = ApiClient.get_orders(registered_user[Key.TOKEN])
        response_json = response.json()
        assert response.status_code == 200, (
            'Статус-код получения заказов пользователя с авторизацией неверный. '
            f'Ожидался: 200, получен: {response.status_code}'
        )
        assert Key.ORDERS in response_json, (
            f'В ответе отсутствует ключ {Key.ORDERS}'
        )
        assert isinstance(response_json.get(Key.ORDERS), list), (
            f'Значение ключа {Key.ORDERS} должно быть списком. '
            f'Получено: {type(response_json.get(Key.ORDERS))}'
        )
        assert response_json.get(Key.SUCCESS) is True, (
            'Флаг успеха отсутствует или неверен. '
            f'Ожидалось: True, получено: {response_json.get(Key.SUCCESS)}'
        )

    @allure.title('Получение заказов без авторизации (ошибка 401)')
    def test_get_orders_unauthorized(self):
        response = ApiClient.get_orders(None)
        response_json = response.json()
        assert response.status_code == 401, (
            'Статус-код получения заказов без авторизации неверный. '
            f'Ожидался: 401, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is False, (
            f'Ожидалось: False, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert response_json.get(Key.MESSAGE) == Error.USER_UNAUTHORIZED, (
            'Текст ошибки не соответствует ожидаемому. '
            f'Ожидалось: "{Error.USER_UNAUTHORIZED}", получено: "{response_json.get(Key.MESSAGE)}"'
        )

        
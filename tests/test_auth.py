import allure
import pytest
from utils.generators import generate_user, USER_DATA, UPDATE_FIELD
from helpers import ApiClient
from constants import Key, Error
from utils.data import REQUIRED_FIELDS


class TestAuth:
    @allure.title('Успешное создание пользователя')
    def test_register_success(self, user_data):
        response = ApiClient.register(
            user_data[Key.EMAIL],
            user_data[Key.PASSWORD],
            user_data[Key.NAME]
        )
        response_json = response.json()
        assert response.status_code == 200, (
            'Статус-код создания пользователя неверный '
            f'Ожидался: 200, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is True, (
            'Флаг успеха отсутствует или неверен. '
            f'Ожидалось: True, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert Key.USER in response_json, (
            f'В ответе отсутствует ключ {Key.USER} с данными пользователя'
        )
        assert Key.TOKEN in response_json, (
            f'В ответе отсутствует ключ {Key.TOKEN}'
        )
        assert Key.REFRESH_TOKEN in response_json, (
            f'В ответе отсутствует ключ {Key.REFRESH_TOKEN}'
        )
        assert response_json.get(Key.TOKEN).startswith(Key.BEARER), (
            f'Токен не имеет префикса {Key.BEARER}'
        )

    @allure.title('Проверка на создание дубликата')
    def test_register_duplicate(self, registered_user):
        response = ApiClient.register(
            registered_user[Key.EMAIL],
            registered_user[Key.PASSWORD],
            registered_user[Key.NAME]
        )
        response_json = response.json()
        assert response.status_code == 403, (
            'Статус-код при создании дубликата неверный. '
            f'Ожидался: 403, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is False, (
            f'Ожидалось: False, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert response_json.get(Key.MESSAGE) == Error.USER_EXISTS, (
            'Текст ошибки не соответствует ожидаемому. '
            f'Ожидалось: "{Error.USER_EXISTS}", получено: "{response_json.get(Key.MESSAGE)}"'
        )

    @pytest.mark.parametrize('email, password, name', REQUIRED_FIELDS)
    @allure.title('Проверка на отсутствие обязательных полей')
    def test_register_missing_field(self, email, password, name):
        response = ApiClient.register(email=email, password=password, name=name)
        response_json = response.json()
        assert response.status_code == 403, (
            'Неверный статус-код при пропуске обязательного поля. '
            f'Ожидался 403, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is False, (
            f'Ожидалось: False, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert response_json.get(Key.MESSAGE) == Error.MISSING_REQUIRED_FIELDS, (
            'Текст ошибки не соответствует ожидаемому. '
            f'Ожидалось: "{Error.MISSING_REQUIRED_FIELDS}", получено: "{response_json.get(Key.MESSAGE)}"'
        )

    @allure.title('Успешная авторизация')
    def test_login_success(self, registered_user):
        response = ApiClient.login(registered_user[Key.EMAIL], registered_user[Key.PASSWORD])
        response_json = response.json()
        assert response.status_code == 200, (
            'Статус-код при авторизации неверный. '
            f'Ожидался: 200, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is True, (
            'Флаг успеха отсутствует или неверен. '
            f'Ожидалось: True, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert Key.USER in response_json, (
            f'В ответе отсутствует ключ {Key.USER} с данными пользователя'
        )
        assert Key.TOKEN in response_json, (
            f'В ответе отсутствует ключ {Key.TOKEN}'
        )
        assert Key.REFRESH_TOKEN in response_json, (
            f'В ответе отсутствует ключ {Key.REFRESH_TOKEN}'
        )
        assert response_json.get(Key.TOKEN).startswith(Key.BEARER), (
            f'Токен не имеет префикса {Key.BEARER}'
        )
        
    @allure.title('Авторизация с неверным паролем')
    def test_login_wrong_password(self, registered_user):
        response = ApiClient.login(registered_user[Key.EMAIL], Key.WRONG_PASSWORD)
        response_json = response.json()
        assert response.status_code == 401, (
            'Статус-код при авторизации с неверным паролем , неверный. '
            f'Ожидался: 401, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is False, (
            f'Ожидалось: False, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert response_json.get(Key.MESSAGE) == Error.INVALID_CREDENTIALS, (
            'Текст ошибки не соответствует ожидаемому. '
            f'Ожидалось: "{Error.INVALID_CREDENTIALS}", получено: "{response_json.get(Key.MESSAGE)}"'
        )

    @pytest.mark.parametrize('update_field, new_value', UPDATE_FIELD)
    @allure.title('Изменение данных с авторизацией')
    def test_update_user_authorized(self, registered_user, update_field, new_value):
        response = ApiClient.update_user(registered_user[Key.TOKEN], **{update_field: new_value})
        response_json = response.json()
        assert response.status_code == 200, (
            'Статус-код изменения данных неверный. '
            f'Ожидался: 200, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is True, (
            'Флаг успеха отсутствует или неверен. '
            f'Ожидалось: True, получено: {response_json.get(Key.SUCCESS)}'
        )
        

    @pytest.mark.parametrize('token, email, password, name', USER_DATA)
    @allure.title('Ошибка при изменения данных неавторизированного пользователя')
    def test_update_user_unauthorized(self, token, email, password, name):
        response = ApiClient.update_user(token, email, password, name)
        response_json = response.json()
        assert response.status_code == 401, (
            'Неверный статус-код изменения данных неавторизированного пользователя. '
            f'Ожидался: 401, получен: {response.status_code}'
        )
        assert response_json.get(Key.SUCCESS) is False, (
            f'Ожидалось: False, получено: {response_json.get(Key.SUCCESS)}'
        )
        assert response_json.get(Key.MESSAGE) == Error.USER_UNAUTHORIZED, (
            'Текст ошибки не соответствует ожидаемому. '
            f'Ожидалось: "{Error.USER_UNAUTHORIZED}", получено: "{response_json.get(Key.MESSAGE)}"'
        )

        
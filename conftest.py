import pytest
from constants import Key
from helpers import ApiClient
from utils.generators import generate_user


@pytest.fixture
def registered_user():
    user_data = generate_user()
    response = ApiClient.register(
        user_data[Key.EMAIL],
        user_data[Key.PASSWORD],
        user_data[Key.NAME]
    )
    response.raise_for_status()
    token = response.json().get(Key.TOKEN)
        
    yield {
        Key.EMAIL: user_data[Key.EMAIL],
        Key.PASSWORD: user_data[Key.PASSWORD],
        Key.NAME: user_data[Key.NAME],
        Key.TOKEN: token
    }
    if token:
        try:
            ApiClient.delete_user(token)
        except Exception:
            pass

@pytest.fixture
def user_data():
    data = generate_user()
    yield data
    try:
        token = ApiClient.get_token(
            data[Key.EMAIL],
            data[Key.PASSWORD]
        )
        if token:
            ApiClient.delete_user(token)
    except Exception:
        pass



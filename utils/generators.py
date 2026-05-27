from faker import Faker
from constants import Key
import uuid


fake = Faker()

def generate_user():
    return {
        Key.EMAIL: uuid.uuid4().hex[:6]+'@yandex.ru',
        Key.PASSWORD: fake.password(),
        Key.NAME: fake.name()
    }

USER_DATA = [
        {Key.TOKEN: None, Key.EMAIL: fake.email(), Key.PASSWORD: None, Key.NAME: None},
        {Key.TOKEN: None, Key.EMAIL: None, Key.PASSWORD: fake.password(), Key.NAME: None},
        {Key.TOKEN: None, Key.EMAIL: None, Key.PASSWORD: None, Key.NAME: fake.name()}
    ]

UPDATE_FIELD = [
    (Key.EMAIL, uuid.uuid4().hex[:5]+'@yandex.ru'),
    (Key.PASSWORD, fake.password()),
    (Key.NAME, fake.name())
]
class Api:
    BASE_URL = "https://stellarburgers.education-services.ru/api"
    AUTH_REGISTER = f'{BASE_URL}/auth/register'
    AUTH_LOGIN = f'{BASE_URL}/auth/login'
    AUTH_USER = f'{BASE_URL}/auth/user'
    ORDERS_CREATE = f'{BASE_URL}/orders'

class Headers:
    JSON = {'Content-Type': 'application/json'}

class Error:
    USER_EXISTS = 'User already exists'
    INVALID_CREDENTIALS = 'email or password are incorrect'
    MISSING_REQUIRED_FIELDS= 'Email, password and name are required fields'
    USER_UNAUTHORIZED = 'You should be authorised'
    INGREDIENT_ERROR = 'Ingredient ids must be provided'
    INTERNAL_SERVER_ERROR = 'Internal Server Error'

class Key:
    EMAIL = 'email'
    PASSWORD = 'password'
    NAME = 'name'
    MESSAGE = 'message'
    SUCCESS = 'success'
    TOKEN = 'accessToken'
    REFRESH_TOKEN = 'refreshToken'
    USER = 'user'
    BEARER = 'Bearer '
    INGREDIENTS = 'ingredients'
    WRONG_PASSWORD = 'WrongPassword123'
    ORDER = 'order'
    ORDERS = 'orders'
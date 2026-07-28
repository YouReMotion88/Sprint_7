import pytest
import requests

from helpers.courier import register_new_courier_and_return_login_password
from urls import LOGIN_COURIER, DELETE_COURIER


@pytest.fixture
def courier():
    # Создаём нового курьера
    login, password, first_name = register_new_courier_and_return_login_password()

    # Получаем id созданного курьера
    login_response = requests.post(
        LOGIN_COURIER,
        data={
            "login": login,
            "password": password
        }
    )

    courier_id = login_response.json()["id"]

    # Передаём данные в тест
    yield {
        "login": login,
        "password": password,
        "first_name": first_name,
        "id": courier_id
    }

    # Удаляем курьера после выполнения теста
    requests.delete(f"{DELETE_COURIER}{courier_id}")
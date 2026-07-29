import pytest
import requests

from helpers.courier import register_new_courier_and_return_login_password
from urls import LOGIN_COURIER, DELETE_COURIER, CREATE_COURIER
from helpers.generator import generate_random_string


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


@pytest.fixture
def delete_courier():
    courier_data = {}

    yield courier_data

    if courier_data:
        login_response = requests.post(
            LOGIN_COURIER,
            data={
                "login": courier_data["login"],
                "password": courier_data["password"]
            }
        )

        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            requests.delete(f"{DELETE_COURIER}{courier_id}")

@pytest.fixture
def registered_courier(delete_courier):
    payload = {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }

    requests.post(CREATE_COURIER, data=payload)

    delete_courier.update({
        "login": payload["login"],
        "password": payload["password"]
    })

    return payload

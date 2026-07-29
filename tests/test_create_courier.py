import requests
import allure

from helpers.generator import generate_random_string
from urls import CREATE_COURIER

class TestCreateCourier:

    @allure.title("Можно создать нового курьера")
    def test_create_courier_returns_201_and_ok_true(self, delete_courier):

        with allure.step("Подготавливаем данные нового курьера"):
            payload = {
                "login": generate_random_string(10),
                "password": generate_random_string(10),
                "firstName": generate_random_string(10)
            }
            # Передаём данные фикстуре для последующего удаления курьера
            delete_courier.update({
                "login": payload["login"],
                "password": payload["password"]    
            })

        with allure.step("Отправляем запрос на создание курьера"):
            response = requests.post(CREATE_COURIER, data=payload)

        with allure.step("Проверяем успешное создание курьера"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}


    # При попытке создать курьера с существующим логином текст
    # сообщения отличается от документации API
    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_cannot_create_duplicate_courier(self, registered_courier):                                         
                                 
        with allure.step("Повторно отправляем запрос с теми же данными"):
            response = requests.post(CREATE_COURIER, data=registered_courier)

        with allure.step("Проверяем, что создать курьера с существующим логином нельзя"):
            assert response.status_code == 409
            assert response.json()["message"] == "Этот логин уже используется"


    @allure.title("Нельзя создать курьера без логина")
    def test_create_courier_without_login(self):
        with allure.step("Подготавливаем данные курьера без логина"):
            payload = {
                "password": generate_random_string(10),
                "firstName": generate_random_string(10)
            }

        with allure.step("Отправляем запрос на создание курьера"):
            response = requests.post(CREATE_COURIER, data=payload)

        with allure.step("Проверяем, что сервер вернул ошибку"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"


    @allure.title("Нельзя создать курьера без пароля")
    def test_create_courier_without_password(self):
        with allure.step("Подготавливаем данные курьера без пароля"):
            payload = {
                "login": generate_random_string(10),
                "firstName": generate_random_string(10)
            }

        with allure.step("Отправляем запрос на создание курьера"):
            response = requests.post(CREATE_COURIER, data=payload)

        with allure.step("Проверяем, что сервер вернул ошибку"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
        
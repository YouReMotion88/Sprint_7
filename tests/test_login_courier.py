import allure
import requests

from urls import LOGIN_COURIER

class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, courier):

        with allure.step("Подготавливаем данные для авторизации"):    
            payload = {
                "login": courier["login"],
                "password": courier["password"]
            }

        with allure.step("Отправляем запрос на авторизацию"):
            response = requests.post(LOGIN_COURIER, data=payload)

        with allure.step("Проверяем успешную авторизацию"):
            assert response.status_code == 200
            assert "id" in response.json()

    @allure.title("Нельзя авторизоваться без логина")
    def test_login_without_login(self):

        with allure.step("Подготавливаем данные без логина"):
            payload = {
                "password": "123456"
            }

        with allure.step("Отправляем запрос на авторизацию"):
            response = requests.post(LOGIN_COURIER, data=payload)

        with allure.step("Проверяем, что сервер вернул ошибку"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для входа"


    # Известное несоответствие API документации:
    # при авторизации без пароля сервер возвращает 504 Service Unavailable
    # вместо ожидаемого 400 Bad Request.
    @allure.title("Нельзя авторизоваться без пароля")                   
    def test_login_without_password(self):                                  
                                                                        
        with allure.step("Подготавливаем данные без пароля"):
            payload = {
                "login": "test_login"
            }

        with allure.step("Отправляем запрос на авторизацию"):
            response = requests.post(LOGIN_COURIER, data=payload)

        with allure.step("Проверяем, что сервер вернул ошибку"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для входа"


    @allure.title("Нельзя авторизоваться с неверным логином")
    def test_login_with_wrong_login(self):

        with allure.step("Подготавливаем данные с неверным логином"):
            payload = {
                "login": "wrong_login",
                "password": "123456"
            }

        with allure.step("Отправляем запрос на авторизацию"):
            response = requests.post(LOGIN_COURIER, data=payload)

        with allure.step("Проверяем, что сервер сообщил об отсутствии учетной записи"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"


    @allure.title("Нельзя авторизоваться с неверным паролем")
    def test_login_with_wrong_password(self, courier):

        with allure.step("Подготавливаем данные с неверным паролем"):
            payload = {
                "login": courier['login'],
                "password": "wrong_password"
            }

        with allure.step("Отправляем запрос на авторизацию"):
            response = requests.post(LOGIN_COURIER, data=payload)

        with allure.step("Проверяем, что сервер сообщил об отсутствии учетной записи"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"


import allure
import requests

from urls import GET_ORDERS


@allure.title("Можно получить список заказов")
def test_get_orders_list():

    with allure.step("Отправляем запрос на получение списка заказов"):
        response = requests.get(GET_ORDERS)

    with allure.step("Проверяем успешный ответ"):
        assert response.status_code == 200
        assert "orders" in response.json()
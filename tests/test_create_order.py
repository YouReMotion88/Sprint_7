import pytest
import requests
import allure

from urls import CREATE_ORDER

class TestCreateOrder:

    @allure.title("Можно создать заказ с разными вариантами цвета")
    @pytest.mark.parametrize(
        "color",
        [
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            []
        ],
        ids=[
            "black",
            "grey",
            "both_colors",
            "without_color"
        ]
    )

    def test_create_order(self, color):
        with allure.step("Подготавливаем данные заказа"):
            payload = {
                "firstName": "Данила",
                "lastName": "Багров",
                "address": "Москва, ул. Пушкина 2",
                "metroStation": 4,
                "phone": "+79999999999",
                "rentTime": 5,
                "deliveryDate": "2026-07-30",
                "comment": "В чем сила, брат?",
                "color": color
            }

        with allure.step("Отправляем запрос на создание заказа"):
            response = requests.post(CREATE_ORDER, json=payload)

        with allure.step("Проверяем успешное создание заказа"):
            assert response.status_code == 201
            assert "track" in response.json()
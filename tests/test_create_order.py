import pytest
import allure

from utils.data_order import CREATE_ORDER_DATA


@allure.suite('Создание заказа POST /api/v1/orders')
class TestCreateOrder:

    @pytest.mark.parametrize("color", [
        (["BLACK"]),
        (["GREY"]),
        (["BLACK", "GREY"]),
        ([]),
    ])
    def test_create_order_with_all_fields(self, create_order_api, color):
        allure.dynamic.title(f'Проверка, создания заказа c color = {color}')
        payload = CREATE_ORDER_DATA.copy()
        payload["color"] = color
        with allure.step(f'Отправляем запрос POST /api/v1/orders на создание заказа с указанием параметра color = {color}'):
            r = create_order_api.create_order(payload=payload)

        with allure.step(f'Проверяем код ответа 201'):
            assert r.status_code == 201
        with allure.step(f'Проверяем наличие параметра "track" в ответе'):
            assert 'track' in r.json().keys()

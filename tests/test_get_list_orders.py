import allure
import json

from utils.courier_helper import delete_courier
from utils.data_courier import INVALID_COURIER
from utils.data_text_errors import LIST_ORDERS_MESSAGE_ERRORS


@allure.suite('Получение списка заказов GET /api/v1/orders')
class TestListOrders:

    @allure.title('Проверка получения списка заказов без указания параметров')
    def test_get_list_orders(self, get_list_orders_api):
        with allure.step(
                f'Отправляем запрос GET /api/v1/orders на получение списка заказов без указания параметров в запросе'):
            r = get_list_orders_api.get_list_orders()
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200
        with allure.step(f'Проверяем, что структура "orders" - cписок'):
            assert isinstance(r_json['orders'], list)
        with allure.step(f'Проверяем количество заказов в ответе - должно быть менее или равно 30'):
            assert len(r_json['orders']) <= 30

    @allure.title('Проверка получения списка заказов по курьеру с заказами')
    def test_get_list_orders_by_courier_with_existing_orders(self, accept_new_order_with_new_courier,
                                                             get_list_orders_api, delete_courier_api):
        order_id, courier_id = accept_new_order_with_new_courier
        with allure.step(
                f'Отправляем запрос GET /api/v1/orders на получение списка заказов по ранее созданному курьеру'):
            r = get_list_orders_api.get_list_orders_by_courier_id(courier_id)
            r_json = r.json()

        try:
            with allure.step(f'Проверяем код ответа 200'):
                assert r.status_code == 200
            with allure.step(f'Проверяем, что структура "orders" - cписок'):
                assert isinstance(r_json['orders'], list)
            with allure.step(f'Проверяем, что у всех заказов "courier_id" в ответе совпадает с запросом'):
                assert all(order['courierId'] == courier_id for order in r_json['orders'])
            with allure.step(f'Проверяем, что у первого в списке заказа "id" совпадает с запросом'):
                assert r_json['orders'][0]['id'] == order_id
        finally:
            try:
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @allure.title('Проверка получения пустого списка заказов по курьеру без заказов')
    def test_get_list_orders_by_courier_with_no_orders(self, create_courier_and_return_id, get_list_orders_api,
                                                       delete_courier_api):
        courier_id = create_courier_and_return_id
        with allure.step(
                f'Отправляем запрос GET /api/v1/orders на получение списка заказов по ранее созданному курьеру'):
            r = get_list_orders_api.get_list_orders_by_courier_id(courier_id)

        try:
            with allure.step(f'Проверяем код ответа 200'):
                assert r.status_code == 200
            with allure.step(f'Проверяем, что в ответе не приходят заказы'):
                assert r.text == '{"orders":[],"pageInfo":{"page":0,"total":0,"limit":30},"availableStations":[]}'
        finally:
            try:
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @allure.title('Проверка, что при отправке несуществующего courier_id вернется ошибка')
    def test_get_list_orders_by_courier_with_invalid_courier_id(self, get_list_orders_api):
        courier_id = INVALID_COURIER['id']
        with allure.step(
                f'Отправляем запрос GET /api/v1/orders на получение списка заказов с указанием несуществующего "courier_id"'):
            r = get_list_orders_api.get_list_orders_by_courier_id(courier_id)

        with allure.step(f'Проверяем код ответа 400'):
            assert r.status_code == 404
        with allure.step(f'Проверяем текст ошибки'):
            assert r.json()['message'] == LIST_ORDERS_MESSAGE_ERRORS['404'].format(courierId=courier_id)

    @allure.title('Проверка получения списка заказов по курьеру для станций 1 и 2')
    def test_get_list_orders_by_courier_id_and_nearest_station_1_or_2(self, accept_new_order_with_new_courier,
                                                                      create_order_api, get_list_orders_api,
                                                                      delete_courier_api):
        nearest_station = json.dumps(["1", "2"])

        _, courier_id = accept_new_order_with_new_courier
        with allure.step(
                f'Отправляем запрос GET /api/v1/orders на получение списка заказов с указанием courier_id и списка nearest_station в запросе'):
            r = get_list_orders_api.get_list_orders_by_courier_id_and_nearest_station(courier_id, nearest_station)
            r_json = r.json()

        try:
            with allure.step(f'Проверяем код ответа 200'):
                assert r.status_code == 200
            with allure.step(f'Проверяем, что структура "orders" - cписок'):
                assert isinstance(r_json['orders'], list)
            with allure.step(f'Проверяем, что у всех заказов "courier_id" в ответе совпадает с запросом'):
                assert all(order['courierId'] == courier_id for order in r_json['orders'])
            with allure.step(
                    f'Проверяем, что у всех заказов код станции метро попадает в список станций, отправленных в запросе'):
                assert all(order['metroStation'] in nearest_station for order in r_json['orders'])
        finally:
            try:
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @allure.title('Проверка получения списка доступных для взятия курьером заказов с limit=10 и page=0')
    def test_get_list_orders_by_limit_10_and_page_0(self, get_list_orders_api):
        limit = 10
        page = 0
        status = 0

        with allure.step(
                f'Отправляем запрос GET /api/v1/orders на получение списка последних 10ти заказов, доступных для взятия курьером'):
            r = get_list_orders_api.get_list_orders_by_limit_and_page(limit, page)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200
        with allure.step(f'Проверяем, что структура "orders" - cписок'):
            assert isinstance(r_json['orders'], list)
        with allure.step(f'Проверяем количество заказов в ответе - должно быть менее или равно 10'):
            assert len(r_json['orders']) <= 10
        with allure.step(f'Проверяем, что у всех заказов "status" в ответе равен 0'):
            assert all(order['status'] == status for order in r_json['orders'])

    @allure.title('Проверка получения списка доступных для взятия курьером заказов с limit=10 и page=0 для станции 110')
    def test_get_list_orders_by_limit_10_and_nearest_station_110(self, get_list_orders_api):
        limit = 10
        page = 0
        nearest_station = json.dumps(["110"])
        status = 0

        with allure.step(
                f'Отправляем запрос GET /api/v1/orders на получение списка последних 10ти заказов, доступных для взятия курьером для станции 110'):
            r = get_list_orders_api.get_list_orders_by_limit_and_nearest_station(limit, page, nearest_station)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200
        with allure.step(f'Проверяем, что структура "orders" - cписок'):
            assert isinstance(r_json['orders'], list)
        with allure.step(f'Проверяем количество заказов в ответе - должно быть менее или равно 10'):
            assert len(r_json['orders']) <= 10
        with allure.step(f'Проверяем, что у всех заказов "metroStation" в ответе равен 110'):
            assert all(order['metroStation'] in nearest_station for order in r_json['orders'])
        with allure.step(f'Проверяем, что у всех заказов "status" в ответе равен 0'):
            assert all(order['status'] == status for order in r_json['orders'])

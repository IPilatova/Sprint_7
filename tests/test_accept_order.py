import allure

from utils.courier_helper import delete_courier
from utils.data_text_errors import ACCEPT_ORDER_MESSAGE_ERRORS
from utils.data_courier import INVALID_COURIER
from utils.data_order import INVALID_ORDER


@allure.suite('Принятие курьером заказа PUT /api/v1/orders/accept/:id')
class TestAcceptOrder:

    @allure.title('Проверка принятия курьером заказа при указании необработанного ранее заказа и существующего курьера')
    def test_accept_order_with_valid_order_id_and_courier_id(self, create_order_and_return_id,
                                                             create_courier_and_return_id, accept_order_api,
                                                             delete_courier_api):
        order_id = create_order_and_return_id
        courier_id = create_courier_and_return_id
        with allure.step(
                f'Отправляем запрос PUT /api/v1/orders/accept/:id на принятие необработанного ранее заказа с указанием существующего "courierId"'):
            r = accept_order_api.accept_order(order_id=order_id, courier_id=courier_id)

        try:
            with allure.step(f'Проверяем код ответа 200'):
                assert r.status_code == 200
            with allure.step(f'Проверяем, что в ответе приходит "ok":true'):
                assert r.text == '{"ok":true}'
        finally:
            try:
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @allure.title('Проверка принятия курьером заказа при указании обработанного ранее заказа')
    def test_accept_order_that_is_already_in_progress(self, create_order_and_return_id,
                                                      create_courier_and_return_id, accept_order_api,
                                                      delete_courier_api):
        order_id = create_order_and_return_id
        courier_id = create_courier_and_return_id
        with allure.step(
                f'Отправляем запрос PUT /api/v1/orders/accept/:id на принятие необработанного ранее заказа'):
            accept_order_api.accept_order(order_id=order_id, courier_id=courier_id)
        with allure.step(
                f'Отправляем повторно запрос PUT /api/v1/orders/accept/:id на принятие этого же заказа'):
            r = accept_order_api.accept_order(order_id=order_id, courier_id=courier_id)

        try:
            with allure.step(f'Проверяем код ответа 409'):
                assert r.status_code == 409
            with allure.step(f'Проверяем текст ошибки'):
                assert r.json()['message'] == ACCEPT_ORDER_MESSAGE_ERRORS['409']
        finally:
            try:
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @allure.title('Проверка, что при отправке запроса без courier_id вернется ошибка')
    def test_cannot_accept_without_courier_id(self, create_order_and_return_id, accept_order_api):
        order_id = create_order_and_return_id
        with allure.step(
                f'Отправляем запрос PUT /api/v1/orders/accept/:id на принятие заказа без параметра "courier_id"'):
            r = accept_order_api.accept_order(order_id=order_id, courier_id=None)

        with allure.step(f'Проверяем код ответа 400'):
            assert r.status_code == 400
        with allure.step(f'Проверяем текст ошибки'):
            assert r.json()['message'] == ACCEPT_ORDER_MESSAGE_ERRORS['400']

    @allure.title('Проверка, что при отправке запроса без order_id вернется ошибка')
    def test_cannot_accept_without_order_id(self, create_courier_and_return_id, accept_order_api, delete_courier_api):
        courier_id = create_courier_and_return_id
        with allure.step(
                f'Отправляем запрос PUT /api/v1/orders/accept/:id на принятие заказа без параметра "order_id"'):
            r = accept_order_api.accept_order(order_id=None, courier_id=courier_id)

        try:
            with allure.step(f'Проверяем код ответа 400'):
                assert r.status_code == 400
            with allure.step(f'Проверяем текст ошибки'):
                assert r.json()['message'] == ACCEPT_ORDER_MESSAGE_ERRORS['400']
        finally:
            try:
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @allure.title('Проверка, что при отправке несуществующего courier_id вернется ошибка')
    def test_cannot_accept_with_invalid_courier_id(self, create_order_and_return_id, accept_order_api):
        order_id = create_order_and_return_id
        with allure.step(
                f'Отправляем запрос PUT /api/v1/orders/accept/:id на принятие заказа c несуществующим "courier_id"'):
            r = accept_order_api.accept_order(order_id=order_id, courier_id=INVALID_COURIER['id'])

        with allure.step(f'Проверяем код ответа 404'):
            assert r.status_code == 404
        with allure.step(f'Проверяем текст ошибки'):
            assert r.json()['message'] == ACCEPT_ORDER_MESSAGE_ERRORS['404_courier']

    @allure.title('Проверка, что при отправке несуществующего order_id вернется ошибка')
    def test_cannot_accept_with_invalid_order_id(self, create_courier_and_return_id, create_order_and_return_id,
                                                 accept_order_api,
                                                 delete_courier_api):
        courier_id = create_courier_and_return_id
        with allure.step(
                f'Отправляем запрос PUT /api/v1/orders/accept/:id на принятие заказа c несуществующим "order_id"'):
            r = accept_order_api.accept_order(order_id=INVALID_ORDER['id'], courier_id=courier_id)

        try:
            with allure.step(f'Проверяем код ответа 404'):
                assert r.status_code == 404
            with allure.step(f'Проверяем текст ошибки'):
                assert r.json()['message'] == ACCEPT_ORDER_MESSAGE_ERRORS['404_order']
        finally:
            try:
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

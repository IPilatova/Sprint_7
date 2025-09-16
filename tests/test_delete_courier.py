import allure

from utils.data_text_errors import DELETE_COURIER_MESSAGE_ERRORS
from utils.data_courier import INVALID_COURIER


@allure.suite('Удаление курьера POST /api/v1/courier/:id')
class TestDeleteCourier:

    @allure.title('Проверка успешного удаления существующего курьера')
    def test_delete_existing_courier(self, create_courier_and_return_id, delete_courier_api):
        courier_id = create_courier_and_return_id
        with allure.step(f'Отправляем запрос POST /api/v1/courier/:id на удаление существующего курьера'):
            r = delete_courier_api.delete_courier(courier_id)

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200
        with allure.step(f'Проверяем, что в ответе приходит "ok":true'):
            assert r.text == '{"ok":true}'

    @allure.title('Проверка, что при отправке запроса без id вернется ошибка')
    def test_cannot_delete_courier_without_id(self, delete_courier_api):
        with allure.step(f'Отправляем запрос POST /api/v1/courier/ без указания courier_id'):
            r = delete_courier_api.delete_courier(courier_id=None)

        with allure.step(f'Проверяем код ответа 400'):
            assert r.status_code == 400
        with allure.step(f'Проверяем текст ошибки'):
            assert r.json()['message'] == DELETE_COURIER_MESSAGE_ERRORS['400']

    @allure.title('Проверка, что при отправке несуществующего id вернется ошибка')
    def test_cannot_delete_courier_with_invalid_id(self, delete_courier_api):
        with allure.step(f'Отправляем запрос POST /api/v1/courier/:id с указанием несуществующего courier_id'):
            r = delete_courier_api.delete_courier(INVALID_COURIER['id'])

        with allure.step(f'Проверяем код ответа 404'):
            assert r.status_code == 404
        with allure.step(f'Проверяем текст ошибки'):
            assert r.json()['message'] == DELETE_COURIER_MESSAGE_ERRORS['404']

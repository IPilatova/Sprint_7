import pytest
import allure

from utils.data_generator import generate_courier_payload
from utils.data_text_errors import CREATE_COURIER_MESSAGE_ERRORS
from utils.courier_helper import login_courier_and_return_id, delete_courier


@allure.suite('Создание курьера POST /api/v1/courier')
class TestCreateCourier:

    @allure.title('Проверка создания курьера с корректно заполненными полями в запросе')
    def test_create_courier_with_valid_login_and_password(self, create_courier_api, login_courier_api,
                                                          delete_courier_api):
        payload = generate_courier_payload()
        with allure.step(
                f'Отправляем запрос POST /api/v1/courier на создание курьера с логином "{payload["login"]}", паролем "{payload["password"]}"'):
            r = create_courier_api.create_courier(payload=payload)

        try:
            with allure.step(f'Проверяем код ответа 201'):
                assert r.status_code == 201
            with allure.step(f'Проверяем, что в ответе приходит "ok":true'):
                assert r.text == '{"ok":true}'
        finally:
            try:
                courier_id = login_courier_and_return_id(login_courier_api, payload=payload)
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @allure.title('Проверка, что нельзя создать двух курьеров с одинаковым логином')
    def test_cannot_create_two_couriers_with_same_login(self, create_courier_api, login_courier_api,
                                                        delete_courier_api):
        payload = generate_courier_payload()
        with allure.step(
                f'Отправляем запрос POST /api/v1/courier на создание курьера с логином "{payload["login"]}"'):
            create_courier_api.create_courier(payload=payload)
        with allure.step(
                f'Отправляем еще раз запрос POST /api/v1/courier на создание курьера с тем же логином "{payload["login"]}"'):
            r = create_courier_api.create_courier(payload=payload)

        try:
            with allure.step(f'Проверяем код ответа 409'):
                assert r.status_code == 409
            with allure.step(f'Проверяем текст ошибки'):
                assert r.json()['message'] == CREATE_COURIER_MESSAGE_ERRORS['409']
        finally:
            try:
                courier_id = login_courier_and_return_id(login_courier_api, payload=payload)
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_validates_required_fields(self, create_courier_api, login_courier_api, delete_courier_api,
                                                      missing_field):
        allure.dynamic.title(f'Проверка, что поле {missing_field} является обязательным')
        payload = generate_courier_payload()
        payload.pop(missing_field)
        with allure.step(
                f'Отправляем запрос POST /api/v1/courier/ на создание курьера без параметра "{missing_field}"'):
            r = create_courier_api.create_courier(payload=payload)

        try:
            with allure.step(f'Проверяем код ответа 400'):
                assert r.status_code == 400
            with allure.step(f'Проверяем текст ошибки'):
                assert r.json()['message'] == CREATE_COURIER_MESSAGE_ERRORS['400']
        finally:
            try:
                courier_id = login_courier_and_return_id(login_courier_api, payload=payload)
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @allure.title(f'Проверка, что поле firstName не является обязательным')
    def test_create_courier_check_first_name_is_not_required(self, create_courier_api, login_courier_api,
                                                             delete_courier_api):
        payload = generate_courier_payload()
        payload.pop("firstName")
        with allure.step(
                f'Отправляем запрос POST /api/v1/courier/ на создание курьера без параметра "firstName"'):
            r = create_courier_api.create_courier(payload=payload)

        try:
            with allure.step(f'Проверяем код ответа 201'):
                assert r.status_code == 201
            with allure.step(f'Проверяем, что в ответе приходит "ok":true'):
                assert r.text == '{"ok":true}'
        finally:
            try:
                courier_id = login_courier_and_return_id(login_courier_api, payload=payload)
                delete_courier(delete_courier_api, courier_id)
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

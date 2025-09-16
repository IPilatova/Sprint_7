import pytest
import allure

from utils.data_text_errors import LOGIN_COURIER_MESSAGE_ERRORS
from utils.courier_helper import login_courier_and_return_id, delete_courier


@allure.suite('Авторизация курьера POST /api/v1/courier/login')
class TestLoginCourier:

    @allure.title('Проверка успешной авторизации курьера в системе')
    def test_login_courier_with_valid_login_and_password(self, create_courier_and_return_credentials, login_courier_api,
                                                         delete_courier_api):
        creds = create_courier_and_return_credentials
        payload = {
            "login": creds["login"],
            "password": creds["password"]
        }
        with allure.step(f'Отправляем запрос POST /api/v1/courier/login на авторизацию курьера'):
            r = login_courier_api.login_courier(payload=payload)
            r_json = r.json()

            try:
                with allure.step(f'Проверяем код ответа 200'):
                    assert r.status_code == 200
                with allure.step(f'Проверяем наличие параметра "id" в ответе'):
                    assert 'id' in r_json.keys()
            finally:
                try:
                    delete_courier(delete_courier_api, r_json['id'])
                except Exception as e:
                    print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_courier_validates_required_fields(self, create_courier_and_return_credentials,
                                                     login_courier_api, delete_courier_api, missing_field):
        allure.dynamic.title(f'Проверка, что параметр "{missing_field}" является обязательным')
        creds = create_courier_and_return_credentials
        payload = {
            "login": creds["login"],
            "password": creds["password"]
        }
        payload.pop(missing_field)
        with allure.step(
                f'Отправляем запрос POST /api/v1/courier/login на авторизацию курьера без параметра "{missing_field}"'):
            r = login_courier_api.login_courier(payload=payload)
            r_json = r.json()

            try:
                with allure.step(f'Проверяем код ответа 400'):
                    assert r.status_code == 400
                with allure.step(f'Проверяем текст ошибки'):
                    assert r_json['message'] == LOGIN_COURIER_MESSAGE_ERRORS['400']
            finally:
                try:
                    delete_courier(delete_courier_api, r_json['id'])
                except Exception as e:
                    print(f'Ошибка при очистке тестовых данных после теста: {e}')

    @pytest.mark.parametrize("invalid_field", ["login", "password"])
    def test_cannot_login_courier_with_invalid_credentials(self, create_courier_and_return_credentials,
                                                           login_courier_api, delete_courier_api, invalid_field):
        allure.dynamic.title(f'Проверка, что нельзя авторизоваться с неверным или несуществующим "{invalid_field}"')
        creds = create_courier_and_return_credentials
        payload = {
            "login": creds["login"],
            "password": creds["password"]
        }
        payload[invalid_field] = '123456'
        with allure.step(
                f'Отправляем запрос POST /api/v1/courier/login на авторизацию курьера c невалидным "{invalid_field}" == "{payload[invalid_field]}"'):
            r = login_courier_api.login_courier(payload=payload)
            r_json = r.json()

        try:
            with allure.step(f'Проверяем код ответа 404'):
                assert r.status_code == 404
            with allure.step(f'Проверяем текст ошибки'):
                assert r_json['message'] == LOGIN_COURIER_MESSAGE_ERRORS['404']
        finally:
            try:
                delete_courier(delete_courier_api, r_json['id'])
            except Exception as e:
                print(f'Ошибка при очистке тестовых данных после теста: {e}')

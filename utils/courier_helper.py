import allure


def login_courier_and_return_id(login_courier_api, payload):
    login_payload = {
        "login": payload["login"],
        "password": payload["password"]
    }
    with allure.step(f'Перед тестом - Отправляем запрос на авторизацию курьера, в ответе получаем "id"'):
        response = login_courier_api.login_courier(payload=login_payload)
        return response.json().get("id")


def delete_courier(delete_courier_api, courier_id):
    with allure.step(f'После теста - Удаляем курьера'):
        delete_courier_api.delete_courier(courier_id)

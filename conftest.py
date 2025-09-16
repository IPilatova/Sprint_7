import pytest
import allure

from api.accept_order import AcceptOrder
from api.create_courier import CreateCourier
from api.login_courier import LoginCourier
from api.delete_courier import DeleteCourier
from api.create_order import CreateOrder
from api.get_list_orders import ListOrders
from api.get_order import OrderByTrack
from utils.data_generator import generate_courier_payload
from utils.data_order import CREATE_ORDER_DATA


@pytest.fixture
def create_courier_api():
    return CreateCourier()


@pytest.fixture
def login_courier_api():
    return LoginCourier()


@pytest.fixture
def delete_courier_api():
    return DeleteCourier()


@pytest.fixture
def create_order_api():
    return CreateOrder()


@pytest.fixture
def get_list_orders_api():
    return ListOrders()


@pytest.fixture
def get_order_api():
    return OrderByTrack()


@pytest.fixture
def accept_order_api():
    return AcceptOrder()


@pytest.fixture
def create_courier_and_return_credentials(create_courier_api):
    payload = generate_courier_payload()
    with allure.step(
            f'Перед тестом - Создаем курьера с логином "{payload["login"]}" и паролем "{payload["password"]}"'):
        create_courier_api.create_courier(payload=payload)
        return payload


@pytest.fixture
def create_courier_and_return_id(create_courier_and_return_credentials, login_courier_api):
    login_payload = {
        "login": create_courier_and_return_credentials["login"],
        "password": create_courier_and_return_credentials["password"]
    }
    with allure.step(
            f'Отправляем запрос на авторизацию курьера, в ответе получаем "id"'):
        response = login_courier_api.login_courier(payload=login_payload)
        return response.json()['id']


@pytest.fixture
def create_order_and_return_track(create_order_api):
    payload = CREATE_ORDER_DATA
    with allure.step(
            f'Перед тестом - Отправляем запрос на создание заказа, в ответе получаем "track"'):
        response = create_order_api.create_order(payload=payload)
        return response.json()['track']


@pytest.fixture
def create_order_and_return_id(create_order_and_return_track, get_order_api):
    track = create_order_and_return_track
    with allure.step(
            f'Перед тестом - По номеру трекинга заказа получаем "id" заказа'):
        response = get_order_api.get_order_by_track(track)
        return response.json()['order']['id']


@pytest.fixture
def accept_new_order_with_new_courier(create_courier_and_return_id, create_order_and_return_id, accept_order_api):
    order_id = create_order_and_return_id
    courier_id = create_courier_and_return_id
    with allure.step(
            f'Перед тестом - Отправляем запрос на принятие курьером с {courier_id=} заказа c {order_id=}'):
        accept_order_api.accept_order(order_id=order_id, courier_id=courier_id)
        return order_id, courier_id

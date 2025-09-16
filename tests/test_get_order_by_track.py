import allure

from utils.data_text_errors import ORDER_BY_TRACK_MESSAGE_ERRORS
from utils.data_order import INVALID_ORDER


@allure.suite('Получение заказа по трекинговому номеру заказа GET /api/v1/orders/track')
class TestOrderByTrack:

    @allure.title('Проверка поиска заказа при указании валидного значения "track"')
    def test_get_order_by_track(self, create_order_and_return_track, get_order_api):
        track = create_order_and_return_track
        with allure.step(
                f'Отправляем запрос GET /api/v1/orders/track на получение "id" заказа по номеру трекинга заказа'):
            r = get_order_api.get_order_by_track(track)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200
        with allure.step(f'Проверяем, что структура "order" - словарь'):
            assert isinstance(r_json['order'], dict)
        with allure.step(f'Проверяем, что номер трекинга заказа в ответе совпадает с "track" в запросе'):
            assert r_json['order']['track'] == track

    @allure.title('Проверка, что при отправке запроса без "track" вернется ошибка')
    def test_cannot_get_order_by_track_without_track(self, get_order_api):
        with allure.step(
                f'Отправляем запрос GET /api/v1/orders/track на получение "id" заказа без параметра "track"'):
            r = get_order_api.get_order_by_track(track=None)

        with allure.step(f'Проверяем код ответа 400'):
            assert r.status_code == 400
        with allure.step(f'Проверяем текст ошибки'):
            assert r.json()['message'] == ORDER_BY_TRACK_MESSAGE_ERRORS['400']

    @allure.title('Проверка, что при отправке несуществующего "track" вернется ошибка')
    def test_cannot_get_order_by_track_with_invalid_track(self, get_order_api):
        with allure.step(
                f'Отправляем запрос GET /api/v1/orders/track на получение "id" заказа с указанием несуществующего "track"'):
            r = get_order_api.get_order_by_track(INVALID_ORDER['track'])

        with allure.step(f'Проверяем код ответа 404'):
            assert r.status_code == 404
        with allure.step(f'Проверяем текст ошибки'):
            assert r.json()['message'] == ORDER_BY_TRACK_MESSAGE_ERRORS['404']

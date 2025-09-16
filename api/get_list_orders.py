import requests
from config import BASE_URL, ENDPOINTS
from utils.logger import log_response

class ListOrders:
    def __init__(self):
        self.response = None

    def get_list_orders(self):
        path = f"{BASE_URL}{ENDPOINTS['LIST_ORDERS']}"
        self.response = requests.get(path)

        log_response(self.response)

        return self.response

    def get_list_orders_by_courier_id(self, courier_id):
        path = f"{BASE_URL}{ENDPOINTS['LIST_ORDERS']}?courierId={courier_id}"
        self.response = requests.get(path)

        log_response(self.response)

        return self.response

    def get_list_orders_by_courier_id_and_nearest_station(self, courier_id, nearest_station):
        path = f"{BASE_URL}{ENDPOINTS['LIST_ORDERS']}?courierId={courier_id}&nearestStation={nearest_station}"
        self.response = requests.get(path)

        log_response(self.response)

        return self.response

    def get_list_orders_by_limit_and_page(self, limit, page):
        path = f"{BASE_URL}{ENDPOINTS['LIST_ORDERS']}?limit={limit}&page={page}"
        self.response = requests.get(path)

        log_response(self.response)

        return self.response

    def get_list_orders_by_limit_and_nearest_station(self, limit, page, nearest_station):
        path = f"{BASE_URL}{ENDPOINTS['LIST_ORDERS']}?limit={limit}&page={page}&nearestStation={nearest_station}"
        self.response = requests.get(path)

        log_response(self.response)

        return self.response
import requests

from config import BASE_URL, ENDPOINTS
from utils.logger import log_response


class AcceptOrder:
    def __init__(self):
        self.response = None

    def accept_order(self, order_id=None, courier_id=None):
        if order_id is None and courier_id is None:
            path = f"{BASE_URL}{ENDPOINTS['ACCEPT_ORDER_NO_ID']}"
        elif order_id is None and courier_id is not None:
            path = f"{BASE_URL}{ENDPOINTS['ACCEPT_ORDER_NO_ID']}?courierId={courier_id}"
        elif order_id is not None and courier_id is None:
            path = f"{BASE_URL}{ENDPOINTS['ACCEPT_ORDER'].replace('{id}', str(order_id))}"
        else:
            path = f"{BASE_URL}{ENDPOINTS['ACCEPT_ORDER'].replace('{id}', str(order_id))}?courierId={courier_id}"
        self.response = requests.put(path)

        log_response(self.response)

        return self.response
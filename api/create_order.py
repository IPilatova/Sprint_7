import requests

from config import BASE_URL, ENDPOINTS
from utils.logger import log_response


class CreateOrder:
    def __init__(self):
        self.response = None

    def create_order(self, payload):
        path = f"{BASE_URL}{ENDPOINTS['CREATE_ORDER']}"
        self.response = requests.post(path, json=payload)

        log_response(self.response)

        return self.response

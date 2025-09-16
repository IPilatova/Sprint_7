import requests

from config import BASE_URL, ENDPOINTS
from utils.logger import log_response


class CreateCourier:
    def __init__(self):
        self.response = None

    def create_courier(self, payload: dict) -> requests.Response:
        path = f"{BASE_URL}{ENDPOINTS['CREATE_COURIER']}"
        self.response = requests.post(path, json=payload)

        log_response(self.response)

        return self.response


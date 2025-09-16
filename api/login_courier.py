import requests

from config import BASE_URL, ENDPOINTS
from utils.logger import log_response


class LoginCourier:
    def __init__(self):
        self.response = None

    def login_courier(self, payload):
        path = f"{BASE_URL}{ENDPOINTS['LOGIN_COURIER']}"
        self.response = requests.post(path, json=payload)

        log_response(self.response)

        return self.response

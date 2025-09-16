import requests

from config import BASE_URL, ENDPOINTS
from utils.logger import log_response


class DeleteCourier:
    def __init__(self):
        self.response = None

    def delete_courier(self, courier_id=None):
        if courier_id is None:
            path = f"{BASE_URL}{ENDPOINTS['DELETE_COURIER_NO_ID']}"
        else:
            path = f"{BASE_URL}{ENDPOINTS['DELETE_COURIER'].replace('{id}', str(courier_id))}"
        self.response = requests.delete(path)

        log_response(self.response)

        return self.response

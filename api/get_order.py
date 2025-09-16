import requests

from config import BASE_URL, ENDPOINTS
from utils.logger import log_response


class OrderByTrack:
    def __init__(self):
        self.response = None

    def get_order_by_track(self, track=None):
        if track is None:
            path = f"{BASE_URL}{ENDPOINTS['ORDER_BY_TRACK']}"
        else:
            path = f"{BASE_URL}{ENDPOINTS['ORDER_BY_TRACK']}?t={track}"
        self.response = requests.get(path)

        log_response(self.response)

        return self.response
BASE_URL = 'https://qa-scooter.praktikum-services.ru'
ENDPOINTS = {
    "CREATE_COURIER": "/api/v1/courier",
    "LOGIN_COURIER": "/api/v1/courier/login",
    "DELETE_COURIER": "/api/v1/courier/{id}",
    "DELETE_COURIER_NO_ID": "/api/v1/courier/",
    "CREATE_ORDER": "/api/v1/orders",
    "LIST_ORDERS": "/api/v1/orders",
    "ORDER_BY_TRACK": "/api/v1/orders/track",
    "ACCEPT_ORDER": "/api/v1/orders/accept/{id}",
    "ACCEPT_ORDER_NO_ID": "/api/v1/orders/accept/"
}
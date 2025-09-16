import allure
from faker import Faker

fake = Faker("ru_RU")

def generate_courier_payload():
    with allure.step(
            f'Перед тестом - Сгенерим рандомные креды курьера для дальнейшего создания курьера'):
        return {
            "login": fake.user_name(),
            "password": fake.password(),
            "firstName": fake.first_name(),
        }
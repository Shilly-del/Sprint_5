import pytest
import random

from selenium import webdriver

# Фикстура драйвера
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

# Фикстура с данными для входа
@pytest.fixture
def test_settings():
    return {
        "base_url": "https://qa-desk.stand.praktikum-services.ru/",
        "user_login": 'pridantsev_31@mail.ru',
        'user_password': 'some_password'
    }

# Фикстура для парметризованного теста регистрации с невалидными email
@pytest.fixture(params=['@mail.ru', 'pridantsev_1323mail.ru', 'pridantsev_1323@.ru', 'pridantsev_1323@mailru', 'pridantsev_1323@mail.r'])
def incorrect_email(request):
    return request.param

# Фикстура для создания объявления
@pytest.fixture
def create_announce():
    return {
        "title": "Пирожки",
        "description": 'Горячие, свежие, с мясом!',
        'price': 75
    }
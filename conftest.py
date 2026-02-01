import pytest
import random

from selenium import webdriver

# Фикстура драйвера
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

# Фикстура для парметризованного теста регистрации с невалидными email
@pytest.fixture(params=['@mail.ru', 'pridantsev_1323mail.ru', 'pridantsev_1323@.ru', 'pridantsev_1323@mailru', 'pridantsev_1323@mail.r'])
def incorrect_email(request):
    return request.param


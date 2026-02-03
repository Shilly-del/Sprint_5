import pytest
import random

from selenium import webdriver

# Фикстура драйвера
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

# Генератор невалидных емайл
def create_invalid_email_list():
    invalid_email_list = []
    new_user = f"pridantsev_{random.randint(1000, 9999)}@mail.ru"

    user_without_name = new_user
    while '@' != user_without_name[0]:
        user_without_name = user_without_name[1:]
    invalid_email_list.append(user_without_name)

    user_without_at = new_user.replace('@', '')
    invalid_email_list.append(user_without_at)

    at_index = new_user.rfind('@')
    dot_index = new_user.rfind('.')
    user_without_mail = f'{new_user[:at_index + 1]}{new_user[dot_index:]}'
    invalid_email_list.append(user_without_mail)

    user_without_dot = new_user.replace('.', '')
    invalid_email_list.append(user_without_dot)

    user_with_invalid_domain = f'{new_user[:dot_index + 2]}'
    invalid_email_list.append(user_with_invalid_domain)
        
    return invalid_email_list

# Фикстура для парметризованного теста регистрации с невалидными email
@pytest.fixture(params=create_invalid_email_list())
def incorrect_email(request):
    return request.param



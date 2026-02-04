import pytest
import random

from selenium import webdriver

# Фикстура драйвера
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()



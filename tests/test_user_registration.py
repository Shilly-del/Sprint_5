import random

from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *


def test_user_registration(driver):

    driver.get(Urls.BASE)

    driver.find_element(*REGISTRATION_LOGIN_BUTTON).click()
    driver.find_element(*NO_ACC_BUTTON).click()

    new_user = f"pridantsev_{random.randint(100, 999)}@mail.ru"

    driver.find_element(*USERNAME_INPUT).send_keys(new_user)
    driver.find_element(*PASSWORD_INPUT).send_keys(Users.VALID_PASSWORD)
    driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(Users.VALID_PASSWORD)

    driver.find_element(*CREATE_ACCOUNT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(USER_AVATAR))

    current_url = driver.current_url

    assert current_url == Urls.NEW_REG
    assert driver.find_element(*USER_AVATAR)
    assert driver.find_element(*USER_NAME)


import random

from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *


def test_user_registration(driver):

    driver.get(BASE_URL)

    driver.find_element(*MainPageLocators.REGISTRATION_LOGIN_BUTTON).click()
    driver.find_element(*FormLocators.NO_ACC_BUTTON).click()

    new_user = f"pridantsev_{random.randint(100, 999)}@mail.ru"

    driver.find_element(*FormLocators.USERNAME_INPUT).send_keys(new_user)
    driver.find_element(*FormLocators.PASSWORD_INPUT).send_keys('any_password')
    driver.find_element(*FormLocators.SUBMIT_PASSWORD_INPUT).send_keys('any_password')

    driver.find_element(*FormLocators.CREATE_ACCOUNT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(MainPageLocators.USER_AVATAR))

    current_url = driver.current_url

    assert current_url == NEW_REG_URL
    assert driver.find_element(*MainPageLocators.USER_AVATAR)
    assert driver.find_element(*MainPageLocators.USER_NAME)


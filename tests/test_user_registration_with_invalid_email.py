import pytest

from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *

def test_user_registration_with_invalid_email(driver, incorrect_email):

    driver.get(Urls.BASE)

    driver.find_element(*REGISTRATION_LOGIN_BUTTON).click()
    driver.find_element(*NO_ACC_BUTTON).click()

    driver.find_element(*USERNAME_INPUT).send_keys(incorrect_email)
    driver.find_element(*PASSWORD_INPUT).send_keys(Users.VALID_PASSWORD)
    driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(Users.VALID_PASSWORD)

    driver.find_element(*CREATE_ACCOUNT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(EMAIL_ERROR))

    assert driver.find_element(*EMAIL_ERROR)
    assert driver.find_element(*PASS_ERROR)
    assert driver.find_element(*SUBMIT_PASS_ERROR)
    assert driver.find_element(*MESSAGE_ERROR)


   

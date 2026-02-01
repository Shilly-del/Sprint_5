import random

from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *

def test_user_registration_with_invalid_email(driver, incorrect_email):

    driver.get(BASE_URL)

    driver.find_element(*MainPageLocators.REGISTRATION_LOGIN_BUTTON).click()
    driver.find_element(*FormLocators.NO_ACC_BUTTON).click()

    driver.find_element(*FormLocators.USERNAME_INPUT).send_keys(incorrect_email)
    driver.find_element(*FormLocators.PASSWORD_INPUT).send_keys('any_password')
    driver.find_element(*FormLocators.SUBMIT_PASSWORD_INPUT).send_keys('any_password')

    driver.find_element(*FormLocators.CREATE_ACCOUNT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(FormLocators.EMAIL_ERROR))

    assert driver.find_element(*FormLocators.EMAIL_ERROR)
    assert driver.find_element(*FormLocators.PASS_ERROR)
    assert driver.find_element(*FormLocators.SUBMIT_PASS_ERROR)
    assert driver.find_element(*FormLocators.MESSAGE_ERROR)


   

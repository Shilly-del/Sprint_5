from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *


def test_user_login(driver):
    
    driver.get(BASE_URL)

    driver.find_element(*MainPageLocators.REGISTRATION_LOGIN_BUTTON).click()

    driver.find_element(*FormLocators.USERNAME_INPUT).send_keys(VALID_LOGIN)
    driver.find_element(*FormLocators.PASSWORD_INPUT).send_keys(VALID_PASSWORD)

    driver.find_element(*FormLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(MainPageLocators.USER_AVATAR))

    current_url = driver.current_url

    assert current_url == LOGIN_URL
    assert driver.find_element(*MainPageLocators.USER_AVATAR)
    assert driver.find_element(*MainPageLocators.USER_NAME)



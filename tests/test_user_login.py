from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *


def test_user_login(driver):
    
    driver.get(Urls.BASE)

    driver.find_element(*REGISTRATION_LOGIN_BUTTON).click()

    driver.find_element(*USERNAME_INPUT).send_keys(Users.VALID_LOGIN)
    driver.find_element(*PASSWORD_INPUT).send_keys(Users.VALID_PASSWORD)

    driver.find_element(*LOGIN_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(USER_AVATAR))

    current_url = driver.current_url

    assert current_url == Urls.LOGIN
    assert driver.find_element(*USER_AVATAR)
    assert driver.find_element(*USER_NAME)



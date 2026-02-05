import requests
import json
import random

from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *
from selenium.webdriver.common.action_chains import ActionChains

def test_autorized_create_announce(driver):

    driver.get(Urls.BASE)

    driver.find_element(*REGISTRATION_LOGIN_BUTTON).click()
    driver.find_element(*NO_ACC_BUTTON).click()

    new_user = f"uzerov_{random.randint(100, 999)}@mail.ru"

    driver.find_element(*USERNAME_INPUT).send_keys(new_user)
    driver.find_element(*PASSWORD_INPUT).send_keys(Users.VALID_PASSWORD)
    driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(Users.VALID_PASSWORD)

    driver.find_element(*CREATE_ACCOUNT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(USER_AVATAR))

    driver.find_element(*CREATE_ANNOUNCEMENT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(ANNOUNCE_TITLE))

    new_title = f"Печеньки_{random.randint(100, 999)}"

    driver.find_element(*ANNOUNCE_TITLE).send_keys(new_title)
    driver.find_element(*CATEGORY_DROPDOWN).click()
    driver.find_element(*CATEGORY_CHOICE).click()
    driver.find_element(*RADIO_CONDITION).click()
    driver.find_element(*TOWN_DROPDOWN).click()
    driver.find_element(*TOWN_CHOICE).click()
    driver.find_element(*ANNOUNCE_DESCRIPTION).send_keys(Announces.DESCRIPTION)
    driver.find_element(*ANNOUNCE_PRICE).send_keys(Announces.PRICE)
    driver.find_element(*ANNOUNCE_PUBLIC).click()

    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(USER_AVATAR))
    element = driver.find_element(*USER_AVATAR)
    ActionChains(driver).move_to_element(element).click().perform()

    element = driver.find_element(*ANNOUNCE_LIST)
    ActionChains(driver).move_to_element(element).perform()
        
    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(ANNOUNCE_LIST))
    assert driver.find_element(By.CSS_SELECTOR, f'.card img[alt="{new_title}"]')

    
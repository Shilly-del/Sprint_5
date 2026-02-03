import requests
import json

from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *
from selenium.webdriver.common.action_chains import ActionChains

def test_autorized_create_announce(driver):

    driver.get(BASE_URL)

    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(REGISTRATION_LOGIN_BUTTON))

    driver.find_element(*REGISTRATION_LOGIN_BUTTON).click()
    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(USERNAME_INPUT))

    driver.find_element(*USERNAME_INPUT).send_keys(VALID_LOGIN)
    driver.find_element(*PASSWORD_INPUT).send_keys(VALID_PASSWORD)

    driver.find_element(*LOGIN_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(USER_AVATAR))

    driver.find_element(*CREATE_ANNOUNCEMENT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(ANNOUNCE_TITLE))

    driver.find_element(*ANNOUNCE_TITLE).send_keys(TITLE)
    driver.find_element(*CATEGORY_DROPDOWN).click()
    driver.find_element(*CATEGORY_CHOICE).click()
    driver.find_element(*RADIO_CONDITION).click()
    driver.find_element(*TOWN_DROPDOWN).click()
    driver.find_element(*TOWN_CHOICE).click()
    driver.find_element(*ANNOUNCE_DESCRIPTION).send_keys(DESCRIPTION)
    driver.find_element(*ANNOUNCE_PRICE).send_keys(PRICE)
    driver.find_element(*ANNOUNCE_PUBLIC).click()

    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(USER_AVATAR))
    element = driver.find_element(*USER_AVATAR)
    ActionChains(driver).move_to_element(element).click().perform()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located((By.CLASS_NAME, "pagination_shell__c6Llq")))
    element = driver.find_element(By.CLASS_NAME, "pagination_shell__c6Llq")
    ActionChains(driver).move_to_element(element).perform()

    last_page = driver.find_element(By.CLASS_NAME, "pagination_shell__c6Llq").text

    pag_space = last_page.rfind(' ')

    last_page = last_page[pag_space:]

    last_url = f'https://qa-desk.stand.praktikum-services.ru/api/profile/listings/{last_page[1:]}'

    print(last_url)

    ls = driver.execute_script("return window.localStorage;")
    token = f'Bearer {ls['token']}'
    headers = {'authorization': token}
    
    res = requests.get(last_url, headers=headers).json()
    
    last_offer = res['offers'][-1]
    print(last_offer)
    
    assert last_offer['name'] == 'Хотдоги'

    
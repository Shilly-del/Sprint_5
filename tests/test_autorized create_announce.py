from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *
from selenium.webdriver.common.action_chains import ActionChains

def test_autorized_create_announce(driver):

    driver.get(BASE_URL)

    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(MainPageLocators.REGISTRATION_LOGIN_BUTTON))

    driver.find_element(*MainPageLocators.REGISTRATION_LOGIN_BUTTON).click()

    driver.find_element(*FormLocators.USERNAME_INPUT).send_keys(VALID_LOGIN)
    driver.find_element(*FormLocators.PASSWORD_INPUT).send_keys(VALID_PASSWORD)

    driver.find_element(*FormLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(MainPageLocators.USER_AVATAR))

    driver.find_element(*MainPageLocators.CREATE_ANNOUNCEMENT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(AnnounceLocators.ANNOUNCE_TITLE))

    driver.find_element(*AnnounceLocators.ANNOUNCE_TITLE).send_keys(TITLE)
    driver.find_element(*AnnounceLocators.CATEGORY_DROPDOWN).click()
    driver.find_element(*AnnounceLocators.CATEGORY_CHOICE).click()
    driver.find_element(*AnnounceLocators.RADIO_CONDITION).click()
    driver.find_element(*AnnounceLocators.TOWN_DROPDOWN).click()
    driver.find_element(*AnnounceLocators.TOWN_CHOICE).click()
    driver.find_element(*AnnounceLocators.ANNOUNCE_DESCRIPTION).send_keys(DESCRIPTION)
    driver.find_element(*AnnounceLocators.ANNOUNCE_PRICE).send_keys(PRICE)
    driver.find_element(*AnnounceLocators.ANNOUNCE_PUBLIC).click()

    WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(MainPageLocators.USER_AVATAR))

    element = driver.find_element(*MainPageLocators.USER_AVATAR)
    ActionChains(driver).move_to_element(element).click().perform() 

    assert WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(AnnounceLocators.CARD))
    
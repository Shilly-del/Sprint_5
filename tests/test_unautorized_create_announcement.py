from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *


def test_unatorized_create_announcement(driver):

    driver.get(BASE_URL)

    driver.find_element(*MainPageLocators.CREATE_ANNOUNCEMENT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(FormLocators.CREATE_ANNOUNCE_UNAUTORIZED))

    assert driver.find_element(By.CSS_SELECTOR, 'form h1[class="h1"]')


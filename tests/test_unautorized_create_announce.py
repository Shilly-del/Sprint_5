from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from constants.locators import *
from constants.constants import *


def test_unatorized_create_announcement(driver):

    driver.get(Urls.BASE)

    driver.find_element(*CREATE_ANNOUNCEMENT).click()

    assert WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(CREATE_ANNOUNCE_UNAUTORIZED))


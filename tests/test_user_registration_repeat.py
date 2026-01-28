import random

from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import LoginPageLocators


def test_user_registration_repeat(driver, test_settings):

    driver.get(test_settings.get('base_url'))

    driver.find_element(*LoginPageLocators.REGISTRATION_LOGIN_BUTTON).click()
    driver.find_element(*LoginPageLocators.NO_ACC_BUTTON).click()

    driver.find_element(*LoginPageLocators.USERNAME_INPUT).send_keys(test_settings.get('user_login'))
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(test_settings.get('user_password'))
    driver.find_element(*LoginPageLocators.SUBMIT_PASSWORD_INPUT).send_keys(test_settings.get('user_password'))

    driver.find_element(*LoginPageLocators.CREATE_ACCOUNT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[class='input_inputError__fLUP9']")))

    assert driver.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[5]/form/div[2]/div[1]/div/div[@class="input_inputError__fLUP9"]')
    assert driver.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[5]/form/div[2]/div[2]/div/div[@class="input_inputError__fLUP9"]')
    assert driver.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[5]/form/div[2]/div[3]/div/div[@class="input_inputError__fLUP9"]')
    assert driver.find_element(By.CSS_SELECTOR, '.input_span__yWPqB')




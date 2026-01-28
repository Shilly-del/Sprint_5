from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import LoginPageLocators


def test_user_login(driver, test_settings):
    
    driver.get(test_settings.get('base_url'))

    driver.find_element(*LoginPageLocators.REGISTRATION_LOGIN_BUTTON).click()

    driver.find_element(*LoginPageLocators.USERNAME_INPUT).send_keys(test_settings.get('user_login'))
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(test_settings.get('user_password'))

    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[class='circleSmall']")))

    current_url = driver.current_url

    assert current_url == 'https://qa-desk.stand.praktikum-services.ru/login'
    assert driver.find_element(*LoginPageLocators.USER_AVATAR)
    assert driver.find_element(*LoginPageLocators.USER_NAME)



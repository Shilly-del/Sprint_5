from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import LoginPageLocators


def test_autorized_create_announce(driver, test_settings, create_announce):

    driver.get(test_settings.get('base_url'))

    driver.find_element(*LoginPageLocators.REGISTRATION_LOGIN_BUTTON).click()

    driver.find_element(*LoginPageLocators.USERNAME_INPUT).send_keys(test_settings.get('user_login'))
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(test_settings.get('user_password'))

    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[class='circleSmall']")))

    driver.find_element(*LoginPageLocators.CREATE_ANNOUNCEMENT).click()

    driver.find_element(*LoginPageLocators.ANNOUNCE_TITLE).send_keys(create_announce.get('title'))
    driver.find_element(*LoginPageLocators.CATEGORY_DROPDOWN).click()
    driver.find_element(*LoginPageLocators.CATEGORY_CHOICE).click()
    driver.find_element(*LoginPageLocators.RADIO_CONDITION).click()
    driver.find_element(*LoginPageLocators.TOWN_DROPDOWN).click()
    driver.find_element(*LoginPageLocators.TOWN_CHOICE).click()
    driver.find_element(*LoginPageLocators.ANNOUNCE_DESCRIPTION).send_keys(create_announce.get('description'))
    driver.find_element(*LoginPageLocators.ANNOUNCE_PRICE).send_keys(create_announce.get('price'))
    driver.find_element(*LoginPageLocators.ANNOUNCE_PUBLIC).click()

    element = driver.find_element(By.CSS_SELECTOR, "[class='circleSmall']")
    driver.execute_script("arguments[0].click();", element)

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[class='circleSmall']")))

    element = driver.find_element(By.CSS_SELECTOR, "[class='grid_twoColumns__HwA+w']")
    driver.execute_script("arguments[0].scrollIntoView();", element)
    
    assert driver.find_elements(By.XPATH, "//*[text()='Пирожки']")
    
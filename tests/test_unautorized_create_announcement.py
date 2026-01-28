from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import LoginPageLocators


def test_unatorized_create_announcement(driver, test_settings):

    driver.get(test_settings.get('base_url'))

    driver.find_element(*LoginPageLocators.CREATE_ANNOUNCEMENT).click()

    WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, 'form h1[class="h1"]')))

    assert driver.find_element(By.CSS_SELECTOR, 'form h1[class="h1"]')


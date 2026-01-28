from selenium.webdriver.common.by import By

class LoginPageLocators:
    USERNAME_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    LOGIN_BUTTON = (By.XPATH, "//*[@type='submit' and text()='Войти']")
    REGISTRATION_LOGIN_BUTTON = (By.XPATH, "//*[text()='Вход и регистрация']")
    LOGOUT_BUTTON = (By.XPATH, "//*[@type='button' and text()='Выйти']")
    USER_AVATAR = (By.CSS_SELECTOR, "[class='circleSmall']")
    USER_NAME = (By.CSS_SELECTOR, "[class='profileText name']")
    NO_ACC_BUTTON = (By.XPATH, "//*[text()='Нет аккаунта']")
    SUBMIT_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='submitPassword']")
    CREATE_ACCOUNT = (By.XPATH, "//*[text()='Создать аккаунт']")
    CREATE_ANNOUNCEMENT = (By.XPATH, "//*[text()='Разместить объявление']")
    ANNOUNCE_TITLE = (By.XPATH, '//*[@id="root"]/div/div[2]/div/form/div[2]/div[1]/div/div/input') 
    ANNOUNCE_DESCRIPTION = (By.XPATH, '//*[@id="root"]/div/div[2]/div/form/div[4]/div/textarea')
    ANNOUNCE_PRICE = (By.XPATH, '//*[@id="root"]/div/div[2]/div/form/div[5]/div/div/input')
    CATEGORY_DROPDOWN = (By.XPATH, '//*[@id="root"]/div/div[2]/div/form/div[2]/div[2]/div[1]/button')
    CATEGORY_CHOICE = (By.XPATH, "//*[text()='Хобби']")
    RADIO_CONDITION = (By.XPATH, '//*[@id="root"]/div/div[2]/div/form/fieldset/div/div[2]/div')
    TOWN_DROPDOWN = (By.XPATH, '//*[@id="root"]/div/div[2]/div/form/div[3]/div[1]/button')
    TOWN_CHOICE = (By.XPATH, "//*[text()='Санкт-Петербург']")
    ANNOUNCE_PUBLIC = (By.XPATH, "//*[text()='Опубликовать']")
    PROFILE_BUTTON = (By.CSS_SELECTOR, '#root > div > div.header_shell__zlCGj > div > div.flexRow > button > svg > path:nth-child(2)')

    

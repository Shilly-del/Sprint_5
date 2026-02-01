from selenium.webdriver.common.by import By

class MainPageLocators:
    REGISTRATION_LOGIN_BUTTON = (By.XPATH, "//*[text()='Вход и регистрация']")
    USER_AVATAR = (By.CSS_SELECTOR, "[class='circleSmall']")
    USER_NAME = (By.CSS_SELECTOR, "[class='profileText name']")
    LOGOUT_BUTTON = (By.XPATH, "//*[@type='button' and text()='Выйти']")
    CREATE_ANNOUNCEMENT = (By.XPATH, "//*[text()='Разместить объявление']")
    HEADER = (By.CLASS_NAME, 'header_flexRow__Xdqv1')
    
class FormLocators:
    USERNAME_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    LOGIN_BUTTON = (By.XPATH, "//*[@type='submit' and text()='Войти']")
    NO_ACC_BUTTON = (By.XPATH, "//*[text()='Нет аккаунта']")
    SUBMIT_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='submitPassword']")
    CREATE_ACCOUNT = (By.XPATH, "//*[text()='Создать аккаунт']")
    MESSAGE_ERROR = (By.CSS_SELECTOR, "[class='input_span__yWPqB']")
    EMAIL_ERROR = (By.XPATH, "//div[@class='input_inputError__fLUP9']//*[@name='email']")
    PASS_ERROR = (By.XPATH, "//div[@class='input_inputError__fLUP9']//*[@name='password']")
    SUBMIT_PASS_ERROR = (By.XPATH, "//div[@class='input_inputError__fLUP9']//*[@name='submitPassword']")
    CREATE_ANNOUNCE_UNAUTORIZED = (By.XPATH, '//*[text()="Чтобы разместить объявление, авторизуйтесь"]')
    


class AnnounceLocators:
    ANNOUNCE_TITLE = (By.CSS_SELECTOR, "input[name='name']") 
    ANNOUNCE_DESCRIPTION = (By.CSS_SELECTOR, "textarea[name='description']")
    ANNOUNCE_PRICE = (By.CSS_SELECTOR, "input[name='price']")
    CATEGORY_DROPDOWN = (By.XPATH, '//*[@id="root"]/div/div[2]/div/form/div[2]/div[2]/div[1]/button')
    CATEGORY_CHOICE = (By.XPATH, "//*[text()='Хобби']")
    RADIO_CONDITION = (By.XPATH, "//div[@class='radioUnput_inputRegular__FbVbr']")
    TOWN_DROPDOWN = (By.XPATH, '//*[@id="root"]/div/div[2]/div/form/div[3]/div[1]/button')
    TOWN_CHOICE = (By.XPATH, "//*[text()='Санкт-Петербург']")
    ANNOUNCE_PUBLIC = (By.XPATH, "//*[text()='Опубликовать']")
    CARD_TITLE = (By.CSS_SELECTOR, "[class='h2']")
    CARD_GRID = (By.CSS_SELECTOR, ".editIcon")
    CARD = (By.XPATH, "//div[@class='card']/div/div/h2[text()='Пирожки']")


    
    



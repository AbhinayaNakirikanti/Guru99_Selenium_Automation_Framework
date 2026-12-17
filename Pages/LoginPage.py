
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_page(self, url):
        self.driver.get(url)

    def enter_user_id(self, user_id):
        self.wait.until(
            EC.visibility_of_element_located(self.USER_ID)
        ).send_keys(user_id)

    def enter_password(self, password):
        self.driver.find_element(
            *self.PASSWORD
        ).send_keys(password)

    def click_login(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        ).click()

    def check_elements(self):
        elements = [
            self.USER_ID,
            self.PASSWORD,
            self.LOGIN_BUTTON,
            self.RESET_BUTTON
        ]

        return all(
            self.driver.find_element(*element).is_displayed()
            for element in elements
        )

    def login(self, user_id, password):
        self.enter_user_id(user_id)
        self.enter_password(password)
        self.click_login()

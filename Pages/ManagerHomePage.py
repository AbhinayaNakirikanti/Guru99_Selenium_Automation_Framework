
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ManagerHomePage:

    MANAGER = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def check_home_elements(self):

        manager = self.wait.until(
            EC.visibility_of_element_located(self.MANAGER)
        )

        customer = self.wait.until(
            EC.visibility_of_element_located(self.NEW_CUSTOMER)
        )

        return manager.is_displayed() and customer.is_displayed()

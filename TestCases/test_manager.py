
import os
from dotenv import load_dotenv
from selenium.webdriver.support.ui import WebDriverWait

from Pages.LoginPage import LoginPage
from Pages.ManagerHomePage import ManagerHomePage
from Utilities.ExcelUtils import ExcelUtils

load_dotenv()


def login_to_application(driver):

    login_page = LoginPage(driver)
    login_page.open_page(os.getenv("BASE_URL"))

    user_id, password = ExcelUtils.read_login_data()

    login_page.login(user_id, password)

    WebDriverWait(driver, 15).until(
        lambda d: d.title == os.getenv("MANAGER_HOME_TITLE")
    )


def test_manager_home_title(driver):

    login_to_application(driver)

    assert driver.title == os.getenv("MANAGER_HOME_TITLE")


def test_manager_home_elements(driver):

    login_to_application(driver)

    page = ManagerHomePage(driver)

    assert page.check_home_elements()

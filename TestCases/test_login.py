
import os
from dotenv import load_dotenv
from selenium.webdriver.support.ui import WebDriverWait

from Pages.LoginPage import LoginPage
from Utilities.ExcelUtils import ExcelUtils

load_dotenv()

def test_login_page_title(driver):

    page = LoginPage(driver)
    page.open_page(os.getenv("BASE_URL"))

    assert driver.title == os.getenv("LOGIN_PAGE_TITLE")


def test_login_page_elements(driver):

    page = LoginPage(driver)
    page.open_page(os.getenv("BASE_URL"))

    assert page.check_elements()


def test_successful_login(driver):

    page = LoginPage(driver)
    page.open_page(os.getenv("BASE_URL"))

    user_id, password = ExcelUtils.read_login_data()

    page.login(user_id, password)

    WebDriverWait(driver, 15).until(
        lambda d: d.title == os.getenv("MANAGER_HOME_TITLE")
    )

    assert driver.title == os.getenv("MANAGER_HOME_TITLE")

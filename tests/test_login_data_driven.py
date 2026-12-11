import time

import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from utilities.data_reader_util import *

#read json file form testdata folder

json_data=read_json_data("C:/Users/Lohani/PycharmProjects/Automation_Framework/testdata\logindata.json")

@pytest.mark.parametrize("testName, email,password,expected",json_data)
def test_login_dd (page, testName, email,password,expected):
    login_page=LoginPage(page)

    login_page.set_login_id(email)
    login_page.set_pwd(password)
    login_page.click_login_button()

    time.sleep(4)





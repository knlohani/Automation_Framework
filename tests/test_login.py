import time
import pytest
from openpyxl.styles.colors import COLOR_INDEX
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.home_page import HomePage
from config import Config  # Configuration file holding credentials


# @pytest.mark.regression
#tests

def test_verify_login_url(page):
    login_page = LoginPage(page)
    actual_login_url = login_page.get_login_page_url()
    print(f"Actual URL: {actual_login_url}")
    print(f"Expected URL: {Config.base_url}")
    assert actual_login_url == Config.base_url, \
        f"URL mismatch! Expected: {Config.base_url}, Actual: {actual_login_url}"


def test_valid_user_login(page):
    login_page = LoginPage(page)
    home_page = HomePage(page)
    login_page.set_login_id(Config.valid_email)
    login_page.login_pwd.fill(Config.valid_pwd)
    login_page.click_login_button()

    expect(home_page.logged_in_as).to_be_visible()
    try:
        expect(home_page.logged_in_as).to_contain_text("Logged in as")
        print("✅ Logged in as text is displayed correctly")
        print(home_page.logged_in_as.text_content())
    except Exception as e:
        print(f"❌ Logged in as text validation failed: {e}")
        raise

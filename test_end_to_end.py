from playwright.sync_api import Page

def test_login_to_app(page:Page):
    page.goto("https://automationexercise.com/")

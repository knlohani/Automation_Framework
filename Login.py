import time
from itertools import count
from venv import logger
import logging

from playwright.sync_api import Page, Playwright, expect
from pytest_playwright.pytest_playwright import browser


def test_login_page(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')

    # expect is playwright way to handel assertions-Auto wait, more reliable, better error handling
    expected_url = "https://automationexercise.com/login"

    try:
        expect(page).to_have_url(expected_url)
        print(f"URL is as per the requirement - {page.url}")
    except AssertionError:
        print("❌ URL mismatch!")
        print(f"Expected URL: {expected_url}")
        print(f"Actual URL: {page.url}")
        raise

    expected_page_title = "Automation Exercise - Signup / Login"

    try:
        expect(page).to_have_title(expected_page_title)
        print(f"Page title is as per the requirement- {page.title()}")
    except AssertionError:
        print(f"Page URL mismatch - \nexpected- {expected_page_title}, \nActual- {page.title()}")
        raise

    # time.sleep(3)

def test_login_page_login_section(playwright:Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto('https://automationexercise.com/login')
    expect_txt= 'Login to your accounts'
    txt=page.get_by_text("Login to your account")

    try:
        expect(txt).to_have_text(expect_txt)
        print(f"Login help text is as per the requirement- {txt}")
    except AssertionError:
        print(f"Login help text is not as per the requirement- {txt}")
        raise

def test_login_page_logo(playwright:Playwright):
    browser=playwright.chromium.launch(headless=True)
    context=browser.new_context()
    page=context.new_page()
    page.goto('https://automationexercise.com/login')
    alt_text=page.get_by_alt_text("Website for automation practice")
    print(alt_text)
    print(f"count-{(alt_text.count())}")

def test_nev_bar_links(playwright:Playwright):
    browser=playwright.chromium.launch(headless=True)
    context=browser.new_context()
    page=context.new_page()
    page.goto('https://automationexercise.com/login')
    nav_list=page.locator(".shop-menu .nav li a")
    for i in range(nav_list.count()):
        print(nav_list.nth(i).text_content().strip())

def test_login_id(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    page.locator("input[data-qa='login-email']").fill("I am Back")
    time.sleep(3)

def test_login_pwd(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    page.locator("input[data-qa='login-password']").fill("I am Back")
    time.sleep(3)

def test_login_signup_id(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    page.locator("input[data-qa='signup-name']").fill("I am Back")
    time.sleep(3)

def test_login_signup_pwd(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    page.locator("input[data-qa='signup-email']").fill("I am Back")
    time.sleep(3)


def test_login_button(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    page.get_by_role('button',name='Login').click()
    time.sleep(3)

def test_signup_button(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    page.get_by_role('button',name='Signup').click()
    time.sleep(3)

def test_subscription(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    sub=page.get_by_role('heading',name='Subscription')
    print(sub.count())
    # time.sleep(3)

def test_subscription_email(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    sub_email = page.locator("#susbscribe_email")
    print(sub_email.count())
    sub_email.fill('kkkkkajdja')
    time.sleep(3)


def test_subscription_submit(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    sub_button = page.locator("i.fa.fa-arrow-circle-o-right")
    print(sub_button.count())
    sub_button.click()
    time.sleep(3)


def test_subscription_txt(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://automationexercise.com/login')
    sub_button = page.get_by_text('Get the most recent updates from our site and be updated your self...')
    print(sub_button.count())
    sub_button.click()
    time.sleep(3)


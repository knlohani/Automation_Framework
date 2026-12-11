from playwright.sync_api import Page

class HomePage:

    def __init__(self, page: Page):
        self.page=page

        #locators
        self.logged_in_as=self.page.get_by_text('Logged in as')

        #Actions Methods

        self.page.locator(".product-overlay p")





from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page

        # ===== Locators =====
        self.login_page_logo=self.page.get_by_alt_text("Website for automation practice")
        self.menu_items=self.page.locator(".shop-menu .nav li a")
        self.login_txt = self.page.get_by_text("Login to your account")
        self.login_id=self.page.locator("input[data-qa='login-email']")
        self.login_pwd= self.page.locator("input[data-qa='login-password']")
        self.login_button= self.page.get_by_role('button',name='Login')

        self.signup_txt = self.page.get_by_text("New User Signup!")
        self.signup_name=self.page.locator("input[data-qa='signup-name']")
        self.signup_email = self.page.locator("input[data-qa='signup-email']")
        self.signup_button = self.page.get_by_role('button', name='Signup')

        self.subscription_txt=self.page.get_by_role('heading', name='Subscription')
        self.subscription_email=self.page.locator("#susbscribe_email")
        self.sub_button = self.page.locator("i.fa.fa-arrow-circle-o-right")
        self.sub_button_text = self.page.get_by_text('Get the most recent updates from our site and be updated your self...')
        self.page_title= self.page.title()



        # ===== Action Methods =====



    def get_login_page_title(self):
        return self.page.title()

    def get_login_page_url(self):
        return self.page.url

    def set_login_id(self, loginid: str):
        '''
        enter login id in the field login id
        '''
        try:
            self.login_id.fill(loginid)
        except Exception as e:
            print(f"Exception while entering login id: {e}")
            raise


    def set_pwd(self, pwd: str):
        '''
        enter pwd in the field login id
        '''
        try:
            self.login_pwd.fill(pwd)
        except Exception as e:
            print(f"Exception while entering pwd: {e}")
            raise


    def click_login_button(self):
        try:
            self.login_button.click()
        except Exception as e:
            print(f"Exception while clicking on login button: {e}")
            raise








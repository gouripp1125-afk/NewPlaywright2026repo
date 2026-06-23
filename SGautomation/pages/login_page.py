from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page:Page):
        self.page=page
        self.txtusername=page.locator("//input[@name='username']")
        self.txtpassword=page.locator("//input[@name='password']")
        self.btnsignin=page.locator("//button[normalize-space()='Sign In']")

    def set_username(self,username):
        self.txtusername.fill(username)

    def set_password(self,password):
        self.txtpassword.fill(password)

    def click_signin(self):
        self.btnsignin.click()


from playwright.sync_api import Page

class HomePage:
    def __init__(self,page:Page):
        self.page=page
        self.btnlogout=page.locator("//button[normalize-space()='Logout']")

    def click_logout(self):
        self.btnlogout.click()
    
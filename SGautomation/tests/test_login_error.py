from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
import allure

@allure.title("Verify Login functionality with invalid Credentials")
def test_login_invalid_credentials(page):
    with allure.step("Launch Chromium Browser adn NAvigate URL"):
        page.goto("https://sgtestinginstituteapp.onrender.com/")
    with allure.step("Validate URL and Title After Navigating the Application URL"):
        expect(page).to_have_url("https://sgtestinginstituteapp.onrender.com/login")
        expect(page).to_have_title("S G Software Testing Institute")
    # Login Action
    with allure.step("Login functionality with invalid Credetials"):
        login=LoginPage(page)
        login.set_username("pgudi")
        login.set_password("pgudi123")
        login.click_signin()
    with allure.step("Validate Error Message for Invalid username or password"):
        errorCredentials=page.locator("//p[normalize-space()='Invalid username or password']")
        expect(errorCredentials).to_have_text("Invalid username or password")
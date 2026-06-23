from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.home_page import HomePage

import allure

@allure.title("Verify Login Logout functionality with valid Credentials")
def test_login_invalid_credentials(page):
    with allure.step("Launch Chromium Browser adn NAvigate URL"):
        page.goto("https://sgtestinginstituteapp.onrender.com/")
    with allure.step("Validate URL and Title After Navigating the Application URL"):
        expect(page).to_have_url("https://sgtestinginstituteapp.onrender.com/login")
        expect(page).to_have_title("S G Software Testing Institute")
    # Login Action
    with allure.step("Login functionality with valid Credetials"):
        login=LoginPage(page)
        login.set_username("pgudi")
        login.set_password("pgudi")
        login.click_signin()
    with allure.step("Validate Home Page for valid username or password"):
        expect(page).to_have_url("https://sgtestinginstituteapp.onrender.com/home")
        expect(page).to_have_title("S G Software Testing Institute")
    # Logout Action
    with allure.step("Perform Logout operation in Home Page"):
        home=HomePage(page)
        home.click_logout()
    with allure.step("Validate URL and Title After Logout from the Application"):
        expect(page).to_have_url("https://sgtestinginstituteapp.onrender.com/login")
        expect(page).to_have_title("S G Software Testing Institute")
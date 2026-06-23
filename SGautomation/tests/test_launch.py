from playwright.sync_api import Page, expect
import allure

@allure.title("Launch Chromium Browser and Validate the URL and Title")
def test_launch_browser(page):
    with allure.step("Launch Chromium Browser adn NAvigate URL"):
        page.goto("https://sgtestinginstituteapp.onrender.com/")
    with allure.step("Capture URL and Title of teh Application"):
        url=page.url
        print("URL of Application:",url)
        title=page.title()
        print("Title of Application:",title)
    with allure.step("Validate URL and Title After Navigating the Application URL"):
        expect(page).to_have_url("https://sgtestinginstituteapp.onrender.com/login")
        expect(page).to_have_title("S G Software Testing Institute")
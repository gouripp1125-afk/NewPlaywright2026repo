from playwright.sync_api import Page, expect, playwright
import pytest
 
@pytest.mark.parametrize("username,password",[("Gouripp","gouri"),("pgudi","pgudi"),("pgudi","pgudi")])
def test_login_data(username,password,page:Page):
    page.goto("https://sgtestinginstituteapp.onrender.com/")
    page.wait_for_timeout(3000)
    page.locator("//input[@name='username']").fill(username)
    page.locator("//input[@name='password']").fill(password)
    page.locator("//button[normalize-space()='Sign In']").click()
    page.wait_for_timeout(3000)
    expect(page).to_have_url("https://sgtestinginstituteapp.onrender.com/home")
    page.locator("//button[normalize-space()='Logout']").click()
    page.wait_for_timeout(3000)
    expect(page).to_have_url("https://sgtestinginstituteapp.onrender.com/login")
 
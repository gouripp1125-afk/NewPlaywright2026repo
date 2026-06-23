from playwright.sync_api import Page, expect
 
def test_selectitems_dropdown(page:Page):
    page.goto("https://demoqa.com/select-menu")
    page.wait_for_timeout(3000)
    page.locator("#cars").scroll_into_view_if_needed()
    page.wait_for_timeout(2000)
    #page.locator("#cars").select_option(label=["Opel","Audi"])
    #page.locator("#cars").select_option(value=["volvo","saab"])
    page.locator("#cars").select_option(index=[0,1])
    page.wait_for_timeout(3000)
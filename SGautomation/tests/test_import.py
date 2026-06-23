from playwright.sync_api import Page, expect
 
def test_import_singlefile(page:Page):
    page.goto("https://the-internet.herokuapp.com/upload")
    page.wait_for_timeout(3000)
    page.locator("//input[@id='file-upload']").set_input_files("./uploads/HTML_Learning.txt")
    page.wait_for_timeout(2000)
    page.locator("//input[@id='file-submit']").click()
    page.wait_for_timeout(3000)
    expect(page.locator("xpath=//h3")).to_have_text("File Uploaded!")
    expect(page.locator("xpath=//h3")).to_contain_text("File Uploaded!")
 
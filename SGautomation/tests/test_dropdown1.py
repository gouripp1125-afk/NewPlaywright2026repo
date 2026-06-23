from playwright.sync_api import Page, expect
 
def test_selectitems_dropdown(page:Page):
    page.goto("file:///C:/AutomationBackupFolders/Demo/Sample.html")
    page.wait_for_timeout(3000)
    # Label
    #page.locator("#tools").select_option(label="Selenium WebDriver")
    #page.locator("#tools").select_option("Selenium WebDriver")
    #Value
    #page.locator("#tools").select_option(value="rc")
    #page.locator("#tools").select_option("rc")
    #Index
    #page.locator("#tools").select_option(index=1)
    # Number of Items in Drop down
    list_items=page.locator("xpath=//select[@id='tools']/option")
    print("Number of Items in the List :", list_items.count())
    # Fetch Text content of each Item
    for i in range(0,list_items.count()):
        content=list_items.nth(i).text_content()
        print("Item Name:",content)
    page.wait_for_timeout(3000)
 
    assert "Selenium WebDriver" in list_items.all_text_contents()
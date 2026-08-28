from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browse = pw.firefox.launch(headless=False)
    page = browse.new_page()
    page.goto("https://www.saucedemo.com/")
    title = page.title()
    assert title == 'Swag Labs'
    browse.close()
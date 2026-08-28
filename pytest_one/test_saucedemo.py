from playwright.sync_api import sync_playwright


def test_title():
    with sync_playwright() as pw:
        browse = pw.firefox.launch(headless=False)
        page = browse.new_page()
        page.goto("https://www.saucedemo.com/")
        title = page.title()
        assert title == 'Swag Labs'
        browse.close()


def test_valid_username():
    with sync_playwright() as pw:
        browse = pw.firefox.launch(headless=False)
        page = browse.new_page()
        page.goto("https://www.saucedemo.com/")

        page.locator("#user-name").fill("standard_user")
        page.locator("#login-button").click()
        error_text = page.locator("h3[data-test='error']").text_content()
        # assert error_text == 'Epic sadface: Username is required'
        assert error_text == 'Epic sadface: Password is required'
        browse.close()


def test_valid_without_credentials():
    with sync_playwright() as pw:
        browse = pw.firefox.launch(headless=False)
        page = browse.new_page()
        page.goto("https://www.saucedemo.com/")

        # page.locator("#user-name").fill("standard_user")
        page.locator("#login-button").click()
        error_text = page.locator("h3[data-test='error']").text_content()
        assert error_text == 'Epic sadface: Username is required'
        browse.close()


def test_valid_password():
    with sync_playwright() as pw:
        browse = pw.firefox.launch(headless=False)
        page = browse.new_page()
        page.goto("https://www.saucedemo.com/")

        # page.locator("#user-name").fill("standard_user")
        page.locator("//input[@id='password']").fill("secret_sauce")
        page.locator("#login-button").click()
        error_text = page.locator("h3[data-test='error']").text_content()
        assert error_text == 'Epic sadface: Username is required'
        browse.close()


def test_valid_username_password():
    with sync_playwright() as pw:
        browse = pw.firefox.launch(headless=False)
        page = browse.new_page()
        page.goto("https://www.saucedemo.com/")

        page.locator("#user-name").fill("standard_user")
        page.locator("//input[@id='password']").fill("secret_sauce")
        page.locator("#login-button").click()

        page.locator("//button[@id='react-burger-menu-btn']").click()
        page.locator("//a[@id='logout_sidebar_link']").wait_for(state="visible")

        text = page.locator("//a[@id='logout_sidebar_link']").text_content()
        assert text == 'Logout'
        browse.close()


def test_logout():
    with sync_playwright() as pw:
        browse = pw.firefox.launch(headless=False)
        page = browse.new_page()
        page.goto("https://www.saucedemo.com/")

        page.locator("#user-name").fill("standard_user")
        page.locator("//input[@id='password']").fill("secret_sauce")
        page.locator("#login-button").click()

        page.locator("//button[@id='react-burger-menu-btn']").click()
        page.locator("//a[@id='logout_sidebar_link']").wait_for(state="visible")

        text = page.locator("//a[@id='logout_sidebar_link']").text_content()
        assert text == 'Logout'
        page.locator("//a[@id='logout_sidebar_link']").click()

        login_text = page.locator("//input[@id='login-button']").get_attribute("value")
        assert login_text == 'Login'
        browse.close()

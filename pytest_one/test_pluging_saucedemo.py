import pytest


@pytest.fixture(scope="function")
def browser_launch(page):
    page.goto("https://www.saucedemo.com/")

    yield page


def test_title(browser_launch):
    title = browser_launch.title()
    assert title == 'Swag Labs'


def test_valid_username(browser_launch):
    browser_launch.locator("#user-name").fill("standard_user")
    browser_launch.locator("#login-button").click()
    error_text = browser_launch.locator("h3[data-test='error']").text_content()
    # assert error_text == 'Epic sadface: Username is required'
    assert error_text == 'Epic sadface: Password is required'


def test_valid_without_credentials(browser_launch):
    # page.locator("#user-name").fill("standard_user")
    browser_launch.locator("#login-button").click()
    error_text = browser_launch.locator("h3[data-test='error']").text_content()
    assert error_text == 'Epic sadface: Username is required'


def test_valid_password(browser_launch):
    # page.locator("#user-name").fill("standard_user")
    browser_launch.locator("//input[@id='password']").fill("secret_sauce")
    browser_launch.locator("#login-button").click()
    error_text = browser_launch.locator("h3[data-test='error']").text_content()
    assert error_text == 'Epic sadface: Username is required'


def test_valid_username_password(browser_launch):
    browser_launch.locator("#user-name").fill("standard_user")
    browser_launch.locator("//input[@id='password']").fill("secret_sauce")
    browser_launch.locator("#login-button").click()

    browser_launch.locator("//button[@id='react-burger-menu-btn']").click()
    browser_launch.locator("//a[@id='logout_sidebar_link']").wait_for(state="visible")

    text = browser_launch.locator("//a[@id='logout_sidebar_link']").text_content()
    assert text == 'Logout'


def test_logout(browser_launch):
    browser_launch.locator("#user-name").fill("standard_user")
    browser_launch.locator("//input[@id='password']").fill("secret_sauce")
    browser_launch.locator("#login-button").click()

    browser_launch.locator("//button[@id='react-burger-menu-btn']").click()
    browser_launch.locator("//a[@id='logout_sidebar_link']").wait_for(state="visible")

    text = browser_launch.locator("//a[@id='logout_sidebar_link']").text_content()
    assert text == 'Logout'
    browser_launch.locator("//a[@id='logout_sidebar_link']").click()

    login_text = browser_launch.locator("//input[@id='login-button']").get_attribute("value")
    assert login_text == 'Login'

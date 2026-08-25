import pytest
from pytest_bdd import given, parsers, scenarios, then, when


pytestmark = pytest.mark.login
scenarios("../features/login.feature")


@given("the login page is open")
def open_login_page(page):
    page.goto("https://practicetestautomation.com/practice-test-login/")


@when("I log in with valid credentials")
def log_in_with_valid_credentials(page, login_page, valid_credentials):
    login_page.login(
        page,
        valid_credentials["username"],
        valid_credentials["password"],
    )


@when(
    parsers.parse(
        'I log in with username "{username}" and password "{password}"'
    )
)
def log_in_with_invalid_credentials(page, login_page, username, password):
    login_page.login(page, username, password)


@then("I should see the successful login page")
def verify_successful_login(page, login_page):
    login_page.verify_valid_login(page)


@then(parsers.parse('I should see the login error "{expected_error}"'))
def verify_login_error(page, login_page, expected_error):
    login_page.verify_invalid_login(page, expected_error)

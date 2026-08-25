import pytest

# Test data lives here, separate from the test logic below.
invalid_login_cases = [
    ("IncorrectUser", "Password123", "Your username is invalid!"),
    ("student", "incorrectPassword", "Your password is invalid!"),
]


@pytest.mark.login
def test_valid_login(page, login_page, valid_credentials):
    login_page.login(
        page, valid_credentials["username"], valid_credentials["password"])
    login_page.verify_valid_login(page)


@pytest.mark.login
@pytest.mark.parametrize("username, password, expected_error", invalid_login_cases)
def test_invalid_login(login_page, page, username, password, expected_error):
    login_page.login(page, username, password)
    login_page.verify_invalid_login(page, expected_error)

import pytest
import os
from login_page import LoginPage
from dotenv import load_dotenv

load_dotenv()


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@pytest.fixture
def valid_credentials():
    return {
        "username": os.getenv("valid_username"),
        "password": os.getenv("valid_password"),
    }
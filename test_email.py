import re
import pytest
from selenium import webdriver


@pytest.fixture(scope="module")
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

test_cases = (
    ("user@example.com", "Password1!", True),      # Happy Path
    ("user@example.com", "password", False),       # No uppercase, digit, or special
    ("user@example", "Password1!", False),         # Invalid email
    ("user@example.com", "Pass1", False),          # Too short
    ("user@example.com", "password1!", False),     # No uppercase
    ("user@example.com", "PASSWORD1!", False),     # No lowercase
    ("user@example.com", "Password!", False),      # No digit
    ("user@example.com", "Password1", False),      # No special char
)

def is_valid_email(email):
    # Simple but effective email pattern: must have something@something.something
    return re.match(r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$", email) is not None

def is_valid_pw(pw):
    if len(pw) < 8:
        return False
    if not re.search(r"[A-Z]", pw):
        return False
    if not re.search(r"[a-z]", pw):
        return False
    if not re.search(r"\d", pw):
        return False
    if not re.search(r"[!@#$%^&*]", pw):
        return False
    return True

def login(email, pw):
    return is_valid_email(email) and is_valid_pw(pw)

@pytest.mark.parametrize("email,password,expected", test_cases)
def test_login_validation(driver, email, password, expected):
    result = login(email, password)
    assert result == expected





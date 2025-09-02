import re
import pytest
from selenium import webdriver

test_cases = [
    ("user@example.com", "Password1!", True),      # Happy Path
    ("user@example.com", "password", False),       # No uppercase, digit, or special
    ("user@example", "Password1!", False),         # Invalid email
    ("user@example.com", "Pass1", False),          # Too short
    ("user@example.com", "password1!", False),     # No uppercase
    ("user@example.com", "PASSWORD1!", False),     # No lowercase
    ("user@example.com", "Password!", False),      # No digit
    ("user@example.com", "Password1", False),      # No special char
]

@pytest.fixture(scope="module")
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def login(email: str, pw: str) -> bool:
    return is_valid_email(email) and is_valid_pw(pw)

def is_valid_email(email: str) -> bool:
    # Simple but effective email pattern: must have something@something.something
    return re.match(r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$", email) is not None

def is_valid_pw(pw: str) -> bool:
    if len(pw) < 8:
        return False
    if not re.search(r"[A-Z]", pw):        # at least one uppercase
        return False
    if not re.search(r"[a-z]", pw):        # at least one lowercase
        return False
    if not re.search(r"\d", pw):           # at least one digit
        return False
    if not re.search(r"[!@#$%^&*]", pw):   # at least one special char
        return False
    return True

@pytest.mark.parametrize("email,password,expected", test_cases)
def test_login_validation(driver, email, password, expected):
    result = login(email, password)
    assert result == expected
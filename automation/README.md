
# SauceDemo Login Automation Testing

## Project Overview
This project contains automated login tests for the SauceDemo website using Python, Selenium WebDriver, and Pytest.

The purpose is to verify successful login and validate error messages for invalid or missing login credentials.

## Tools & Technologies
- Python 3.12
- Selenium WebDriver 4.55.0
- Pytest 9.2.0
- Visual Studio Code

## Automated Test Scenarios

| Test Case | Description | Expected Result |
|---|---|---|
| test_valid_login | Login with valid credentials | Products page is displayed |
| test_invalid_login | Login with incorrect password | Invalid credentials error appears |
| test_empty_username | Login without username | Username required error appears |
| test_empty_password | Login without password | Password required error appears |

## Project Structure

QA-Automation/
- conftest.py
- test_login.py
- requirements.txt
- README.md

## Installation

1. Clone the repository.
2. Install the required packages:

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest -v -s
```

## Test Results

All four automated login test scenarios passed in the latest recorded execution.

## Website Under Test

https://www.saucedemo.com/

## Author
Khaled Mohamed Mosleh

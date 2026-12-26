import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_valid_login():
    driver = webdriver.Chrome()

    try:
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()

        wait = WebDriverWait(driver, 10)

        username = wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        )
        username.send_keys("standard_user")

        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        products_title = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        )

        assert products_title.text == "Products"

        time.sleep(5)

    finally:
        driver.quit()


def test_invalid_login():
    driver = webdriver.Chrome()

    try:
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()

        wait = WebDriverWait(driver, 10)

        username = wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        )
        username.send_keys("standard_user")

        driver.find_element(By.ID, "password").send_keys("wrong_password")
        driver.find_element(By.ID, "login-button").click()

        error_message = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        )

        assert error_message.text == (
            "Epic sadface: Username and password do not match "
            "any user in this service"
        )

        time.sleep(5)

    finally:
        driver.quit()


def test_empty_username():
    driver = webdriver.Chrome()

    try:
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()

        wait = WebDriverWait(driver, 10)

        password = wait.until(
            EC.visibility_of_element_located((By.ID, "password"))
        )
        password.send_keys("secret_sauce")

        driver.find_element(By.ID, "login-button").click()

        error_message = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        )

        assert error_message.text == "Epic sadface: Username is required"

        time.sleep(5)

    finally:
        driver.quit()

def test_empty_password(driver):
    driver.get("https://www.saucedemo.com/")

    wait = WebDriverWait(driver, 10)

    username = wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )
    username.send_keys("standard_user")

    driver.find_element(By.ID, "login-button").click()

    error_message = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='error']")
        )
    )

    assert error_message.text == "Epic sadface: Password is required"
    time.sleep(5)
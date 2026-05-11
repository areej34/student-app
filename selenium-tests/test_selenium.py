"""
Selenium tests for the deployed Flask app.
Runs in a Docker container that connects to a Selenium standalone-chrome container
on the same Docker network as the app.
"""
import time
import os
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

APP_URL = os.getenv('APP_URL', 'http://web:5000')
SELENIUM_URL = os.getenv('SELENIUM_URL', 'http://selenium:4444/wd/hub')


def make_driver():
    opts = Options()
    opts.add_argument('--headless=new')
    opts.add_argument('--no-sandbox')
    opts.add_argument('--disable-dev-shm-usage')
    opts.add_argument('--window-size=1280,800')
    return webdriver.Remote(command_executor=SELENIUM_URL, options=opts)


def test_homepage_loads():
    """Selenium Test 1: page loads and shows correct heading."""
    print(f"\n>>> Test 1: GET {APP_URL}")
    driver = make_driver()
    try:
        driver.get(APP_URL)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, 'title'))
        )
        heading = driver.find_element(By.ID, 'title').text
        assert heading == 'Student Records', f"Expected 'Student Records', got '{heading}'"
        print("    PASSED: homepage heading is correct")
    finally:
        driver.quit()


def test_add_student_via_form():
    """Selenium Test 2: add a student via the form, verify it appears in the list."""
    print(f"\n>>> Test 2: add student via form")
    driver = make_driver()
    try:
        driver.get(APP_URL)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, 'name'))
        )
        driver.find_element(By.ID, 'name').send_keys('Ali Khan')
        driver.find_element(By.ID, 'roll').send_keys('FA21-BCT-001')
        driver.find_element(By.ID, 'addBtn').click()

        # Wait for the redirected page to load and contain the new entry
        WebDriverWait(driver, 10).until(
            lambda d: 'Ali Khan' in d.find_element(By.TAG_NAME, 'body').text
        )
        body_text = driver.find_element(By.TAG_NAME, 'body').text
        assert 'Ali Khan' in body_text
        assert 'FA21-BCT-001' in body_text
        print("    PASSED: student was added and is visible on the page")
    finally:
        driver.quit()


if __name__ == '__main__':
    try:
        test_homepage_loads()
        test_add_student_via_form()
        print("\n=== All Selenium tests passed ===")
        sys.exit(0)
    except Exception as e:
        print(f"\n=== Selenium tests FAILED: {e} ===")
        sys.exit(1)

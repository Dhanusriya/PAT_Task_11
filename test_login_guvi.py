import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Browser Setup Function
def launch_browser():

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--remote-allow-origins=*")

    service = Service("chromedriver-win64/chromedriver.exe")

    driver = webdriver.Chrome(service=service, options=chrome_options)

    return driver


# ---------------------------------------------------TEST CASE 1--------------------------------------------------------
# Validate Login Button URL
# ----------------------------------------------------------------------------------------------------------------------

def test_login_button_url():

    driver = launch_browser()

    driver.get("https://www.guvi.in/")
    time.sleep(5)

    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "login-btn"))).click()

    WebDriverWait(driver, 20).until(EC.visibility_of_element_located((By.ID, "email")))

    actual_url = driver.current_url

    assert "sign-in" in actual_url

    driver.quit()


# ---------------------------------------------------TEST CASE 2--------------------------------------------------------
# Validate Username and Password Fields
# ----------------------------------------------------------------------------------------------------------------------

def test_username_password_fields():

    driver = launch_browser()

    driver.get("https://www.guvi.in/sign-in/")
    time.sleep(5)

    username = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "email")))

    password = driver.find_element(By.ID, "password")

    assert username.is_displayed()
    assert username.is_enabled()

    assert password.is_displayed()
    assert password.is_enabled()

    driver.quit()


# ---------------------------------------------------TEST CASE 3--------------------------------------------------------
# Validate Submit Button Functionality
# ----------------------------------------------------------------------------------------------------------------------

def test_submit_button_functionality():

    driver = launch_browser()

    driver.get("https://www.guvi.in/sign-in/")
    time.sleep(5)

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "email")))\
        .send_keys("your_email@gmail.com")

    driver.find_element(By.ID, "password").send_keys("your_password")

    driver.find_element(By.ID, "login-btn").click()

    time.sleep(5)

    assert "https://www.guvi.in" in driver.current_url

    driver.quit()

#-------------------------------------------------TESTCASE 4------------------------------------------------------------
# Validate negative testcase - empty username and password
#-----------------------------------------------------------------------------------------------------------------------

def test_empty_username_password():
    driver = launch_browser()
    driver.get("https://www.guvi.in/sign-in/")
    WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, "login-btn"))).click()
    time.sleep(2)

    assert "sign-in" in driver.current_url
    driver.quit()
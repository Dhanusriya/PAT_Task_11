import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.maximize_window()

driver.get("https://www.guvi.in/")

login = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "login-btn")))
login.click()

WebDriverWait(driver, 10).until(EC.url_contains("sign-in"))

username = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "email")))
username.send_keys("dhanusriyasugananth@gmail.com")

password = driver.find_element(By.ID, "password")
password.send_keys("Dh@nu@028")

submit = driver.find_element(By.ID, "login-btn")
submit.click()

time.sleep(5)

driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time

training_ground_url = "https://techstepacademy.com/training-ground"
driver = webdriver.Chrome()
driver.get(training_ground_url)

opt1_field_xpath = '//*[@id="ipt1"]'
opt1_field = driver.find_element(By.XPATH, opt1_field_xpath)
opt1_field.send_keys("test otp1 field")
time.sleep(4)
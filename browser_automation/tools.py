from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.expected_conditions import alert_is_present
from selenium.webdriver.common.by import By

from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://techstepacademy.com/training-ground")

# print("before alert")
# WebDriverWait(driver, 10).until(alert_is_present())
# print("after alert")

sel = driver.find_element(By.ID, 'sel1')
my_select = Select(sel)
print(my_select.options)

sel2 = my_select.select_by_value("second")
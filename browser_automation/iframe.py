from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://techstepacademy.com/iframe-training")

iframe = driver.find_element(By.CSS_SELECTOR, "iframe")

# switch to iframe
driver.switch_to.frame(iframe)
welcome_text = driver.find_element(By.CSS_SELECTOR, "#block-ec928cee802cf918d26c > div > div > p")
welcome_text.text

# switch back to the page
driver.switch_to.default_content()
title_text = driver.find_element(By.CSS_SELECTOR, "#block-5d3de848045889000188d389 > div > div > p")
title_text.text
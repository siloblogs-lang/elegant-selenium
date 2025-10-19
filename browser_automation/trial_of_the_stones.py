from selenium import webdriver
from selenium.webdriver.common.by import By

page_url = "https://techstepacademy.com/trial-of-the-stones"
chrome_driver = webdriver.Chrome()
chrome_driver.get(page_url)

id_input_field_1 = "r1Input"
id_input_field_2 = "r2Input"
id_input_field_3 = "r3Input"

id_button_1 = "r1Btn"
id_button_2 = "r2Butn"
id_button_3 = "r3Butn"
id_check_button = "checkButn"

input_field_1 = chrome_driver.find_element(By.ID, id_input_field_1)
input_field_2 = chrome_driver.find_element(By.ID, id_input_field_2)
input_field_3 = chrome_driver.find_element(By.ID, id_input_field_3)

input_field_1.send_keys("rock")
button_1 = chrome_driver.find_element(By.ID, id_button_1)
button_1.click()

answer_1_locator = '//*[@id="passwordBanner"]/h4'
answer_1_element = chrome_driver.find_element(By.XPATH, answer_1_locator)
print(answer_1_element.text.strip())
answer_1_text = answer_1_element.text.strip()

input_field_2.send_keys(answer_1_text)
button_2 = chrome_driver.find_element(By.ID, id_button_2)
button_2.click()

input_field_3.send_keys("Jessica")
button_3 = chrome_driver.find_element(By.ID, id_button_3)
button_3.click()

check_button = chrome_driver.find_element(By.ID, id_check_button)
check_button.click()

final_answer_xpath = '//*[@id="trialCompleteBanner"]/h4'
final_answer = chrome_driver.find_element(By.XPATH, final_answer_xpath).text.strip()
print(final_answer)
assert final_answer == "Trial Complete"

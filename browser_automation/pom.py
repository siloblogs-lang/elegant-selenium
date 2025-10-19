from selenium import webdriver
from pages.training_ground_page import TrainningGroundPage
from pages.trial_page import TrialPage

# Test Setup
browser = webdriver.Chrome()
test_value = 'it worked'


# test Trial Page
trial_page = TrialPage(driver=browser)
trial_page.go()
trial_page.riddle_of_stone_input.input_text("rock")
trial_page.riddle_of_stone_button.click()

input() 

# Test Training page
traning_page = TrainningGroundPage(driver=browser)
traning_page.go()
print(traning_page.button1.text)
assert traning_page.button1.text == 'Button1'
traning_page.button1.click()

input()
browser.quit()
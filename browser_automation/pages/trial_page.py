from selenium.webdriver.common.by import By
from .base_element import BaseElement
from .base_page import BasePage

class TrialPage(BasePage):

    url = 'https://techstepacademy.com/trial-of-the-stones'

    # using ID locator to locate precise element
    @property
    def riddle_of_stone_input(self):
        locator = (By.ID, "r1Input")
        return BaseElement(self.driver, by=locator[0], value=locator[1])
    
    # using CSS selector to find element by ID and makes code more readable
    @property
    def riddle_of_stone_button(self):
        locator = (By.CSS_SELECTOR, "button#r1Btn")
        return BaseElement(self.driver, by=locator[0], value=locator[1])

    @property
    def riddle_of_secrets_input(self):
        locator = (By.CSS_SELECTOR, "input#r2Input")
        return BaseElement(self.driver, by=locator, value=locator[1])
    
    @property
    def riddle_of_secrets_button(self):
        locator = (By.CSS_SELECTOR, "button#r2Butn")
        return BaseElement(self.driver, by=locator[0], value=locator[1])
    



    # def __init__(self, driver):
    #     self.driver = driver
    #     self.url = 'https://techstepacademy.com/trial-of-the-stones'

    # def go(self):
    #     self.driver.get(self.url)

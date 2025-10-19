from selenium.webdriver.common.by import By
from .base_element import BaseElement
from .base_page import BasePage

class TrainningGroundPage(BasePage):

    url = "https://techstepacademy.com/trial-of-the-stones"

    @property
    def button1(self):
        locator = (By.ID, 'b1')
        return BaseElement(driver=self.driver, 
                           by=locator[0], 
                           value=locator[1])


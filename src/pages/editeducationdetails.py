from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class EditEducationDetails(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'click_edit_edc_details' : (By.ID , 'ContentPlaceHolder1_hlEditEducational')
    }

    def goto_edit_edc_details(self):
        self.click_edit_edc_details.click()


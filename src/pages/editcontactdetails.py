from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class EditContactDetails(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'edit_btn' : (By.ID , 'ContentPlaceHolder1_hlEditContact'),
        'yes_btn' : (By.ID, 'ContentPlaceHolder1_RadioButtonList1_0'),
        'save_btn' : (By.ID, 'ContentPlaceHolder1_btnSubmit'),
        'cancel_btn' : (By.ID, 'ContentPlaceHolder1_btncancel'),
    }

    def go_to_edit_contact_details(self):
        self.edit_btn.click()

    def click_yes_btn(self):
        self.yes_btn.click()

    def click_save_btn(self):
        self.save_btn.click()

    def click_cancel_btn(self):
        self.cancel_btn.click()

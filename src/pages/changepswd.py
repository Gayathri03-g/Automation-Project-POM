from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class ChangePswd(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'change_pswd':(By.ID, 'ContentPlaceHolder1_btnChngPassword'),
        'cpswd':(By.ID, 'ContentPlaceHolder1_tbOldpassword'),
        'npswd':(By.ID, 'ContentPlaceHolder1_tbNewPassword'),
        'save' : (By.ID, 'ContentPlaceHolder1_btnsave'),
        'cancel' : (By.ID, 'ContentPlaceHolder1_btnCancel')
    }

    def change_password(self):
        self.change_pswd.click()

    def current_pswd(self,cpswd):
        self.cpswd.send_keys(cpswd)

    def new_pswd(self,npswd):
        self.npswd.send_keys(npswd)

    def save_pswd(self):
        self.save.click()

    def cancel_pswd(self):
        self.cancel.click()

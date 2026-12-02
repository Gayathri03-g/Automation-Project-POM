from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class SkillgunMain(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'mobile' : (By.ID, 'ContentPlaceHolder1_tbPhoneNumber'),
        'email' : (By.ID, 'ContentPlaceHolder1_tbEmail'),
        'pswd' : (By.ID, 'ContentPlaceHolder1_tbPassword'),
        'cb' : (By.ID, 'lblPolicyAgreement'),
        'lgn' : (By.ID, 'ContentPlaceHolder1_btnLogin')
    }

    def enter_mobile(self,mobile):
        self.mobile.send_keys(mobile)

    def enter_email(self,email):
        self.email.send_keys(email)

    def enter_pswd(self,pswd):
        self.pswd.send_keys(pswd)

    def click_cb(self):
        self.cb.click()

    def click_lgn(self):
        self.lgn.click()
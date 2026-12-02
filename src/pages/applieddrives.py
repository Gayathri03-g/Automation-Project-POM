from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class AppliedDrives(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'applied_drives_btn' : (By.ID, 'ContentPlaceHolder1_ahrefapplieddrive'),
        'gohome' : (By.XPATH, '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div[1]/fieldset/div[2]/a')
    }

    def goto_applied_drives(self):
        self.applied_drives_btn.click()

    def gohome_btn(self):
        self.gohome.click()



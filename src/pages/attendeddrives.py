from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class AttendedDrives(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'attended_drives_btn' : (By.ID, 'ContentPlaceHolder1_ahrefattenddrive'),
        'gotohome' : (By.XPATH, '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[4]/a')
    }

    def goto_attended_drives(self):
        self.attended_drives_btn.click()

    def gotohome_btn(self):
        self.gotohome.click()



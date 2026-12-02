from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class ScheduledDriveTests(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'scheduled_drive_tests_btn' : (By.ID, 'ContentPlaceHolder1_a3'),
        'go_to_home' : (By.XPATH, '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[2]/button')
    }

    def goto_scheduled_drive_tests(self):
        self.scheduled_drive_tests_btn.click()

    def gohome_btn(self):
        self.go_to_home.click()



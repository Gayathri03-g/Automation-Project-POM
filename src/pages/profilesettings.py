from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class ProfileSettings(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'profile_settings' : (By.XPATH, '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[4]/div[3]/a'),
        'add_technologies' : (By.XPATH, 'ContentPlaceHolder1_btnAddMore'),
        # 'add_lang' : (By.XPATH, 'c'),
    }

    def click_profile(self):
        self.profile_settings.click()

    # def add_tech(self):
    #     self.add_technologies.click()
    #
    # def add_language(self):
    #     self.add_language().click()





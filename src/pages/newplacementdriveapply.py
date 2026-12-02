from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory
class NewPlacementDriveApply(PageFactory):
    def __init__(self, driver):
        self.driver = driver

    locators = {
        'new_placement' : (By.ID, 'ContentPlaceHolder1_ahrefnewdrive'),
        'go_home' : (By.XPATH, '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[2]/fieldset/div[2]/div/a')
    }
    def click_new_placement(self):
        self.new_placement.click()

    def gohome(self):
        self.go_home.click()
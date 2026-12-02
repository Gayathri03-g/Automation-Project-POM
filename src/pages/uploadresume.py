from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class UploadResume(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'click_uploadresume_btn' : (By.ID , 'ContentPlaceHolder1_hlUploadResume'),
        'browse' : (By.ID, 'ContentPlaceHolder1_btnBrowse'),
        'upload' : (By.ID, 'ContentPlaceHolder1_btnUpload'),
        'goto_home' : (By.XPATH , '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div[2]/div[2]/a')
    }

    def goto_upload_resume(self):
        self.click_uploadresume_btn.click()

    def browse_btn(self):
        self.browse.click()

    def upload_btn(self):
        self.upload.click()

    def goto_home_btn(self):
        self.goto_home.click()

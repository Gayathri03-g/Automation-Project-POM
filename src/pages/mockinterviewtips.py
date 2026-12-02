from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class MockInterviewTips(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'mock_interview_tips_btn' : (By.XPATH , '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[5]/div[4]/a'),
        'go_tohome' : (By.XPATH, '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div[4]/a')
    }

    def goto_mock_interview_tips(self):
        self.mock_interview_tips_btn.click()

    def go_home_btn(self):
        self.go_tohome.click()



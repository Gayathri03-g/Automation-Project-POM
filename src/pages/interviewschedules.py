from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class InterviewSchedules(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'interview_sch_btn' : (By.ID , 'ContentPlaceHolder1_ahrefInterview'),
        'go_home' : (By.XPATH , '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[2]/fieldset/div[4]/a')
    }

    def goto_interview_sch(self):
        self.interview_sch_btn.click()

    def goto_go_home(self):
        self.go_home.click()


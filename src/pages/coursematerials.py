from selenium.webdriver.common.by import By
from seleniumpagefactory import PageFactory

class CourseMaterials(PageFactory):
    def __init__(self, driver):
        self.driver = driver
    locators = {
        'course_materials_btn' : (By.ID, 'a1'),
        'go_tohome' : (By.XPATH, '/html/body/form/div[3]/div/div[1]/div/div[1]/div[1]/div/div/div/div[3]/a')
    }

    def goto_course_materials(self):
        self.course_materials_btn.click()

    def go_home_btn(self):
        self.go_tohome.click()



from selenium import webdriver
import time

from src.pages.applieddrives import AppliedDrives
from src.pages.attendeddrives import AttendedDrives
from src.pages.changepswd import ChangePswd
from src.pages.coursematerials import CourseMaterials
from src.pages.editcontactdetails import EditContactDetails
from src.pages.editeducationdetails import EditEducationDetails
from src.pages.interviewschedules import InterviewSchedules
from src.pages.mockinterviewtips import MockInterviewTips
from src.pages.profilesettings import ProfileSettings
from src.pages.scheduleddrivetests import ScheduledDriveTests
from src.pages.skillgunmain import SkillgunMain
from src.pages.newplacementdriveapply import NewPlacementDriveApply
from src.pages.uploadresume import UploadResume

driver = webdriver.Chrome()

def test_login():
    driver.get("https://skillgun.com/")
    s = SkillgunMain(driver)
    s.enter_mobile('6300685480')
    time.sleep(3)
    s.enter_email('gayathrivadla0308@gmail.com')
    s.enter_pswd('Skillgun@2026')
    time.sleep(3)
    s.click_cb()
    time.sleep(10)
    s.click_lgn()
    time.sleep(3)
    assert 'Home' in driver.current_url

def test_new_placement():
    n = NewPlacementDriveApply(driver)
    n.click_new_placement()
    time.sleep(3)
    assert 'NewPlacementDrive' in driver.current_url

def test_go_home():
    n = NewPlacementDriveApply(driver)
    n.gohome()
    time.sleep(3)
    assert 'Home' in driver.current_url

def test_profile_settings():
    p = ProfileSettings(driver)
    p.click_profile()
    time.sleep(3)
    assert 'ProfileSetting' in driver.current_url

# def test_add_technologies():
#     p = ProfileSettings(driver)
#     p.add_tech()
#     time.sleep(3)
#     assert 'ProfileSetting' in driver.current_url
#     driver.close()

def test_change_pswd():
    c = ChangePswd(driver)
    c.change_password()
    time.sleep(3)
    c.current_pswd('Skillgun@2026')
    time.sleep(2)
    c.new_pswd('Skillgun@2026')
    time.sleep(2)
    c.save_pswd()
    time.sleep(5)
    c.cancel_pswd()
    time.sleep(3)
    assert 'ProfileSetting' in driver.current_url

def test_edit_contact_details():
    e = EditContactDetails(driver)
    e.go_to_edit_contact_details()
    time.sleep(3)
    e.click_yes_btn()
    time.sleep(3)
    e.click_save_btn()
    time.sleep(5)
    assert 'EditContactDetails' in driver.current_url
    e.click_cancel_btn()
    time.sleep(3)

def test_edit_educational_details():
    ee = EditEducationDetails(driver)
    ee.goto_edit_edc_details()
    time.sleep(3)
    assert 'EducationDetails' in driver.current_url
    driver.back()
    time.sleep(3)

def test_upload_resume():
    u = UploadResume(driver)
    u.goto_upload_resume()
    time.sleep(3)
    u.browse_btn()
    time.sleep(10)
    u.upload_btn()
    time.sleep(3)
    assert 'UploadResume' in driver.current_url
    u.goto_home_btn()
    time.sleep(3)

def test_interview_shedules():
    ins = InterviewSchedules(driver)
    ins.goto_interview_sch()
    time.sleep(3)
    assert 'Interviews' in driver.current_url
    ins.goto_go_home()
    time.sleep(3)

def test_applied_drives():
    ad = AppliedDrives(driver)
    ad.goto_applied_drives()
    time.sleep(3)
    assert 'AppliedDrives' in driver.current_url
    ad.gohome_btn()
    time.sleep(3)

def test_attended_drives():
    atd = AttendedDrives(driver)
    atd.goto_attended_drives()
    time.sleep(3)
    assert 'AttendedDriveDetails' in driver.current_url
    atd.gotohome_btn()
    time.sleep(3)

def test_schedule_drive_tests():
    sdt = ScheduledDriveTests(driver)
    sdt.goto_scheduled_drive_tests()
    time.sleep(3)
    assert 'ScheduledDriveTests' in driver.current_url
    sdt.gohome_btn()
    time.sleep(3)

def test_course_materials():
    cm = CourseMaterials(driver)
    cm.goto_course_materials()
    time.sleep(3)
    assert 'CourseMaterial' in driver.current_url
    cm.go_home_btn()
    time.sleep(3)

def test_mock_interview_tips():
    mit = MockInterviewTips(driver)
    mit.goto_mock_interview_tips()
    time.sleep(3)
    assert 'MockInterviewTips' in driver.current_url
    mit.go_home_btn()
    time.sleep(3)
    driver.close()


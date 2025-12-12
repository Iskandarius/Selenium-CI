import time
from time import sleep

from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.video_page import VideoPage


def test_login_chrome(driver_chrome):
    driver_chrome.get("https://my.proweb.uz/log-in")
    login_page = LoginPage(driver_chrome)
    login_page.enter_phone_number("my@proweb.uz")
    time.sleep(2)
    login_page.click_btn_next()
    login_page.enter_password("proweb3106632")
    time.sleep(2)
    login_page.click_btn_submit()
    try:
        login_page.click_btn_sessions()
        time.sleep(2)
        login_page.click_btn_finish()
    except:
        pass

    home_page = HomePage(driver_chrome)
    home_page.click_video_inst()
    # time.sleep(2)
    # home_page.click_fullscreen_btn()
    # time.sleep(10)
    # home_page.click_fullscreen_exit()
    time.sleep(10)

    home_page.click_profile_icon()
    time.sleep(2)
    home_page.click_exit_btn()
    time.sleep(2)
    home_page.click_confirm_exit()

    # video_page = VideoPage(driver_chrome)



def test_login_edge(driver_edge):
    driver_edge.get("https://my.proweb.uz/log-in")
    login_page = LoginPage(driver_edge)
    login_page.enter_phone_number("my@proweb.uz")
    time.sleep(2)
    login_page.click_btn_next()
    login_page.enter_password("proweb3106632")
    time.sleep(2)
    login_page.click_btn_submit()
    try:
        login_page.click_btn_sessions()
        time.sleep(2)
        login_page.click_btn_finish()
    except:
        pass

    home_page = HomePage(driver_edge)
    home_page.click_video_inst()
    # time.sleep(2)
    # home_page.click_fullscreen_btn()
    # time.sleep(10)
    # home_page.click_fullscreen_exit()
    time.sleep(10)

    home_page.click_profile_icon()
    time.sleep(2)
    home_page.click_exit_btn()
    time.sleep(2)
    home_page.click_confirm_exit()



# def test_login_firefox(driver_firefox):
#     driver_firefox.get("https://my.proweb.uz/log-in")
#     login_page = LoginPage(driver_firefox)
#     login_page.enter_phone_number("my@proweb.uz")
#     time.sleep(2)
#     login_page.click_btn_next()
#     login_page.enter_password("proweb3106632")
#     time.sleep(2)
#     login_page.click_btn_submit()
#     try:
#         login_page.click_btn_sessions()
#         time.sleep(2)
#         login_page.click_btn_finish()
#     except:
#         pass
#
#     home_page = HomePage(driver_firefox)
#     home_page.click_video_inst()
#     time.sleep(2)
#     home_page.click_fullscreen_btn()
#     time.sleep(10)
#     home_page.click_fullscreen_exit()
#     time.sleep(2)
#
#     home_page.click_profile_icon()
#     time.sleep(2)
#     home_page.click_exit_btn()
#     time.sleep(2)
#     home_page.click_confirm_exit()




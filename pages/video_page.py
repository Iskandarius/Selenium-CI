from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

class VideoPage:
    def __init__(self, driver):
        self.driver = driver
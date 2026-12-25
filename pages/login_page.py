from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE = "http://127.0.0.1:8765"

class LoginPage:
    # —— 定位器集中一层：页面改版只改这里 ——
    ACCOUNT = (By.NAME, "account")
    PASSWORD = (By.NAME, "password")
    CAPTCHA = (By.NAME, "captcha")
    CAPTCHA_CODE = (By.CSS_SELECTOR, "p code")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    MSG = (By.CSS_SELECTOR, ".msg")
    H1 = (By.TAG_NAME, "h1")
    LOGOUT = (By.LINK_TEXT, "退出登录")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
    
    def open(self):
        self.driver.get(BASE + "/")
        self.wait.until(EC.presence_of_element_located(self.ACCOUNT))
        return self

    def input_account(self, account):
        self.wait.until(EC.presence_of_element_located(self.ACCOUNT)).send_keys(account)

    def input_password(self, password):
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def input_captcha(self, captcha=None):
        if captcha is None:
            captcha = self.driver.find_element(*self.CAPTCHA_CODE).text
        self.driver.find_element(*self.CAPTCHA).send_keys(captcha)

    def submit(self):
        self.driver.find_element(*self.SUBMIT).click()

    def login(self, account, password, captcha=None):
        self.open()
        self.input_account(account)
        self.input_password(password)
        self.input_captcha(captcha)
        self.submit()
        return self

    def logout(self):
        self.driver.find_element(*self.LOGOUT).click()

    def get_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.MSG)).text

    def get_title(self):
        return self.driver.find_element(*self.H1).text

    def wait_url(self, part):
        self.wait.until(EC.url_contains(part))
        return self
        
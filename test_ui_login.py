import os, sys
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # 导入 pages.login_page
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "05_代码")))
from login_demo import USERS
from pages.login_page import LoginPage

@pytest.fixture
def driver():
    d = webdriver.Chrome()

    try:
        yield d
    finally:
        d.quit()

@pytest.fixture
def page(driver):
    return LoginPage(driver)

def test_01_login_success_home(page, driver):
    page.login("admin_01", USERS["admin_01"]["pwd"]).wait_url("/home")
    assert page.get_title() == "首页"
    assert driver.find_element(By.TAG_NAME, "code").text == "admin_01"   # 首页「当前用户」

def test_02_wrong_password(page):
    page.login("admin_01", "Wrong123")
    assert page.get_message() == "账号或密码错误"

def test_03_empty_account(page):
    page.login("", USERS["admin_01"]["pwd"])
    assert page.get_message() == "请输入账号"

def test_04_wrong_captcha(page):
    page.login("admin_01", USERS["admin_01"]["pwd"], captcha="0000")  # 真码只可能 1000-9999
    assert page.get_message() == "验证码错误"

def test_05_first_login_redirect_change_pwd(page):
    page.login("test_01", USERS["test_01"]["pwd"]).wait_url("/change-pwd")            # first_login=True
    assert page.get_title() == "请修改初始密码"

def test_06_logout_back_to_login(page):
    page.login("admin_01", USERS["admin_01"]["pwd"]).wait_url("/home")
    page.logout()
    page.wait_url("login")
    assert page.get_title() == "登录"
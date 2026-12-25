import os,sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

sys.path.insert(0, os.path.abspath(os.path.join(
                os.path.dirname(__file__),"..", "05_代码")))
from login_demo import USERS

BASE = "http://127.0.0.1:8765"
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
driver.get(BASE + "/")
wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))

print("1 ID       :", len(driver.find_elements(By.ID, "account")), "个 - 0 证明页面无id(反例) ")
print("2 NAME     :", driver.find_element(By.NAME, "account").tag_name)
print("3 CLASS    :", driver.find_element(By.CLASS_NAME, "card").tag_name)
print("4 TAG      :", driver.find_element(By.TAG_NAME, "h1").text)
print("5 CSS      :", driver.find_element(By.CSS_SELECTOR, "p code").text, "- 明文验证码")
print("6 XPATH    :", driver.find_element(By.XPATH, "//label[text()='账号']/following-sibling::input[1]").get_attribute("name"))

driver.find_element(By.NAME, "account").send_keys("admin_01")
driver.find_element(By.NAME, "password").send_keys(USERS["admin_01"]["pwd"])
driver.find_element(By.NAME, "captcha").send_keys(driver.find_element(By.CSS_SELECTOR, "p code").text)
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
wait.until(EC.url_contains("/home"))
print("7 LINK    :", driver.find_element(By.LINK_TEXT, "退出登录").get_attribute("href"))
print("8 PARTIAL :", driver.find_element(By.PARTIAL_LINK_TEXT, "退出").text)
driver.quit()
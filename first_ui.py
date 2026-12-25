from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()             # 首次会自动定位/下载 chromedriver（要联网）
driver.get("http://127.0.0.1:8765/")    # 每次打开都会生成一个新的验证码
wait = WebDriverWait(driver, 10)        # 全篇只用显式等待，不写 sleep

# 靶场页面没有 id，按 name 定位（F12 已核对）
wait.until(EC.presence_of_element_located((By.NAME, "account"))).send_keys("admin_01")
driver.find_element(By.NAME, "password").send_keys("Qa2026ok")

code = driver.find_element(By.CSS_SELECTOR, "p code").text       # 现读页面上的明文验证码
driver.find_element(By.NAME, "captcha").send_keys(code)
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

wait.until(EC.url_contains("/home"))                             # admin_01 成功跳 /home
assert driver.find_element(By.TAG_NAME, "h1").text == "首页"      # 没跳成功这里会红
driver.save_screenshot("first_login.png")                        # 证据图落在 10_M4_UI自动化
print("OK 首页:", driver.find_element(By.TAG_NAME, "h1").text)
driver.quit()
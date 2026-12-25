# login-ui-test · 登录模块 UI 自动化（M4）

> **本项目是 M4 阶段（2026-12-21 – 2027-01-10）的代码仓。** 12/22 起写代码，第一条 `first_ui.py` 已跑通（见下表）。
> 计划：`..\01_计划文档\本周计划_12-21至12-24.md`（M4 前 4 天，12h）· 进度唯一真源：`..\00_从这里开始.md` §〇

## 一句话

用 **Selenium + Page Object** 对登录页做 UI 自动化：8 个定位 → 6 条 UI 用例全绿 → 封装 `LoginPage` → `pytest --html=report.html` 出报告。

## 状态（2026-12-22）

| 项 | 状态 |
|---|---|
| 仓库 | 本地 `git init` 已做（main 分支，初始提交 58cf40b），**GitHub 远期待建**（建好后把 URL 填这里）；`first_ui.py` / `first_login.png` 尚未 commit |
| 代码 | **6 条 UI 用例全绿（12/23，`pytest -v` 6 passed in 57.22s）**：`test_ui_login.py`（fixture 每条用例新 driver + `finally: d.quit()`；helper `login()` / `get_msg()`）= ①成功进首页 ②密码错「账号或密码错误」③账号空「请输入账号」④验证码错「验证码错误」⑤`test_01` 首登跳改密页 ⑥退出回登录页；`locators_demo.py` 8 种定位各实测一次（见下「8 定位实测」）。更早：`first_ui.py` 第一条跑通（12/22）。**PO 封装 / 报告 / GitHub 远期待做** |
| selenium | **4.21.0 已装**进 Anaconda py3.8（`G:/Desktop/instrument/Anaconda3/Anaconda3--python3.8.8/python.exe`；系统/内置 Python 3.13 里没有）；本机 Chrome 158 |

## 计划节奏（12/21–12/24，以周计划为准）

| 日期 | 做什么 |
|---|---|
| 12/21 | 重扫岗位 + 投 3 家 + Selenium 第一行 —— **实况：12/21 只出了简历 v1，未做；顺延** |
| 12/22 | 装 selenium + 第一条跑通 ✅；**8 定位顺延到 12/23** |
| 12/23 | **8 定位 + 6 条用例 ✅**（16:15，`6 passed in 57.22s`）；投递段见入口 §〇 |
| 12/24 | 封装 `LoginPage`（open / input_account / input_password / input_captcha / submit / get_message）+ `pytest --html=report.html` + 建 GitHub 仓 `login-ui-test` + 投余下凑本周 10 家 |

## 定位器备忘（2026-12-22 F12 核对：靶场页面没有任何 id）

被测页 `http://127.0.0.1:8765`（由 `..\05_代码\login_demo.py` 起，GET `/` 或 `/login` 均为登录页）

| 元素 | 定位器 | 备注 |
|---|---|---|
| 账号输入 | `By.NAME, "account"` | |
| 密码输入 | `By.NAME, "password"` | 密码取值以 `login_demo.py` 第 30–33 行 `USERS` 为准；**字面量在读写过程中会被替换成假值，别手抄、别按注释敲** |
| 验证码输入 | `By.NAME, "captcha"` | |
| 登录按钮 | `By.CSS_SELECTOR, "button[type='submit']"` | 无 id、无 name、无 class |
| 验证码数字 | `By.CSS_SELECTOR, "p code"` | 演示简化：明文 `<code>`；**生产是图片/短信验证码，勿照搬** |
| 错误/提示条 | `By.CSS_SELECTOR, ".msg"` | 只有校验失败时才出现；文案取 `.text` |
| 记住我 | `By.NAME, "remember"` | checkbox |
| 页面标题 | `By.TAG_NAME, "h1"` | 登录页「登录」/ 首页「首页」/ 改密页「请修改初始密码」 |
| 退出登录 | `By.LINK_TEXT, "退出登录"` | 只在首页；`href=/logout` → 302 回 `/login` |

**页面流转**：POST `/login` 成功 → `admin_01` 302 去 `/home`；`test_01`（`first_login=True`）302 去 `/change-pwd`（首次强制改密）；失败 200 回登录页并带 `.msg`。错误文案按校验顺序：`请输入验证码` → `验证码已失效，请刷新后重试` → `验证码错误` → `请输入账号` → `账号长度需为 4-16 位…` → `请输入密码` / `密码需 6-20 位且包含字母和数字` → `账号已锁定…` → `账号或密码错误`。

## 8 定位实测（12/23，`locators_demo.py`）

```
1 ID       : 0 个 - 0 证明页面无id(反例)      ← find_elements 数个数；页面确实没有任何 id
2 NAME     : input                            ← By.NAME "account"
3 CLASS    : div                              ← By.CLASS_NAME "card"
4 TAG      : 登录                             ← By.TAG_NAME "h1"
5 CSS      : 6176 - 明文验证码                 ← By.CSS_SELECTOR "p code"（每次刷新都变）
6 XPATH    : account                          ← //label[text()='账号']/following-sibling::input[1]
7 LINK     : http://127.0.0.1:8765/logout     ← By.LINK_TEXT "退出登录"（登录后首页才有）
8 PARTIAL  : 退出登录                          ← By.PARTIAL_LINK_TEXT "退出"
```

`pytest test_ui_login.py -v` → **6 passed in 57.22s**（6 条用例见上「状态」表；每条用例新开一个 driver ≈ 9 秒/条，主要是 Chrome 启动耗时）。

**手敲易错**：`find_element`（单数，返回元素）vs `find_elements`（复数，返回 list，没有 `.text/.tag_name`）；XPath 函数是 `text()` 不是 `tsxt()`；`"p code"` 中间的空格不能省；字典 key 要引号 `USERS["admin_01"]`；`@pytest.fixture` 不是 `@pytext`。

## 坑与排障（2026-12-22）

1. **页面没有 id** —— 一律 `By.NAME` / `By.CSS_SELECTOR` / `By.TAG_NAME` / `By.LINK_TEXT`，别写 `By.ID`
2. **解释器** —— 必须用 Anaconda py3.8 跑（`G:/Desktop/instrument/Anaconda3/Anaconda3--python3.8.8/python.exe`）；selenium 锁 `4.21.0`（12/22 实测可用版本；pip 21 升最新版未验证，别随手 `pip install -U`）
3. **靶场要先起** —— 在 `05_代码` 下 `"$PY" login_demo.py` 常驻；8765 不通先查端口 `netstat -ano | grep 8765`
4. **验证码现读现填** —— 每次 `driver.get` 换新码、60 秒过期；手抄的旧码报「验证码错误」/「验证码已失效」
5. **5 次失败锁 60 秒** —— 同一 session 连续失败 5 次 →「账号已锁定，请 60 秒后再试」；每条用例用新 driver（新 session）可避开互相影响
6. **截图是相对路径** —— `save_screenshot("first_login.png")` 落在当前工作目录，必须先 `cd 10_M4_UI自动化` 再跑
7. **`driver.quit()` 没包 `try/finally`** —— 断言失败时 Chrome 窗口会残留；12/23 改 pytest fixture（`yield driver`）时解决

## 跑法（3 行）

```bash
PY="G:/Desktop/instrument/Anaconda3/Anaconda3--python3.8.8/python.exe"
cd "G:/Users/henryz/WorkBuddy/软件测试求职/05_代码" && "$PY" login_demo.py     # 终端 A 常驻
cd "G:/Users/henryz/WorkBuddy/软件测试求职/10_M4_UI自动化" && "$PY" first_ui.py  # 终端 B 跑
```

## 目录约定（写之前先看）

- 靶场/被测页面：用 M3 的 `..\05_代码\` 里的登录靶场，**不要复制进本夹**
- 产物（报告 / 截图）进本夹；`.gitignore` 已排除 `report.html`、`__pycache__/`、`.pytest_cache/`
- 本文件保持更新：目录结构 / PO 分层说明 / 定位与等待策略 / 跑法 3 行 / 已知问题

## 不要把什么放这里

- 计划文档 → `..\01_计划文档\`
- 用例集 / 缺陷单 → `..\03_登录模块用例\`、`..\04_缺陷与实测\`
- 投递记录 → `..\02_投递\投递台账.csv`

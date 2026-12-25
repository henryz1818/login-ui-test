# login-ui-test · 登录模块 UI 自动化（M4）

> **本项目是 M4 阶段（2026-12-21 – 2027-01-10）的代码仓。** 12/22 第一条 `first_ui.py` → 12/23 8 定位 + 6 条用例 → 12/25 PO 封装 + 报告 + 推 GitHub（见下表）。
> 计划：`..\01_计划文档\本周计划_12-21至12-24.md`（M4 前 4 天，12h）· 进度唯一真源：`..\00_从这里开始.md` §〇

## 一句话

用 **Selenium + Page Object** 对登录页做 UI 自动化：8 个定位 → 6 条 UI 用例全绿 → 封装 `LoginPage` → `pytest --html=report.html` 出报告。

## 状态（2026-12-25）

| 项 | 状态 |
|---|---|
| 仓库 | 本地 **commit `b27c9aa`（12/25，7 files，226 insertions）**；GitHub **`https://github.com/henryz1818/login-ui-test`** 已推送（main 跟踪 origin/main）。`report.html` 本地生成不入库（`.gitignore` 排除），`ui-report.png` 入库作证据 |
| 代码 | **M4 第 1 周闭环**：`pages/login_page.py`（**PO 封装 12/25**）+ `test_ui_login.py`（6 条用例改调 LoginPage，**12/25 `pytest -v` 6 passed in 00:00:29**，报告 `report.html`、截图 `ui-report.png` 6 行 Passed）+ `locators_demo.py` 8 定位 + `first_ui.py` 起步（12/22） |
| selenium | **4.21.0 已装**进 Anaconda py3.8（`G:/Desktop/instrument/Anaconda3/Anaconda3--python3.8.8/python.exe`；系统/内置 Python 3.13 里没有）；本机 Chrome 158 |

## 计划节奏（12/21–12/24，以周计划为准）

| 日期 | 做什么 |
|---|---|
| 12/21 | 重扫岗位 + 投 3 家 + Selenium 第一行 —— **实况：12/21 只出了简历 v1，未做；顺延** |
| 12/22 | 装 selenium + 第一条跑通 ✅；**8 定位顺延到 12/23** |
| 12/23 | **8 定位 + 6 条用例 ✅**（16:15，`6 passed in 57.22s`）；投递段见入口 §〇 |
| 12/24 | 封装 `LoginPage` + `pytest --html=report.html` + 建 GitHub 仓 `login-ui-test` + 投余下凑本周 10 家 —— **实况：12/24 只出了简历 v1.1，本行全部顺延到 12/25；投递未做** |
| 12/25 | **PO 封装 + 6 条用例改调 PO + 报告 + commit `b27c9aa` + push `login-ui-test` ✅**（pytest 6 passed 00:00:29）；投递仍 0 家（见入口 §〇） |

## 目录结构

```
10_M4_UI自动化\
├─ pages\login_page.py      PO：定位器（类属性）+ 动作方法 + 读取方法，不含断言
├─ test_ui_login.py         6 条 UI 用例：fixture（driver / page）+ 断言都在这层
├─ locators_demo.py         8 种定位各试一次的演示脚本（12/23）
├─ first_ui.py              第一条起步脚本（12/22，手敲，保留对照）
├─ first_login.png          first_ui.py 跑通截图（首页·admin_01）
├─ report.html              pytest --html 报告（本地生成，不入库）
├─ ui-report.png            报告整页截图（6 行 Passed，入库证据）
├─ README.md / .gitignore
```

## PO 分层说明

| 层 | 在哪 | 放什么 | 不放什么 |
|---|---|---|---|
| 定位器层 | `LoginPage` 类属性（`ACCOUNT` / `PASSWORD` / `CAPTCHA` / `CAPTCHA_CODE` / `SUBMIT` / `MSG` / `H1` / `LOGOUT`） | 8 组 `(By.XXX, "值")` 元组；页面改版只改这里 | 不写流程 |
| 动作层 | `LoginPage` 方法：`open` / `input_account` / `input_password` / `input_captcha` / `submit` / `login`（组合动作）/ `logout` | 显式等待 + 填值 + 点击；`input_captcha(None)` 现读明文验证码 | **不放 assert** |
| 读取层 | `get_message()`（等 `.msg` 可见并取文案）、`get_title()`（`h1` 文案）、`wait_url(part)`（等 URL 包含并返回 self 供链式调用） | 只返回页面事实 | 不判断对错 |
| 断言层 | `test_ui_login.py` 里的 `assert` | 期望值全部在测试层：文案、标题、跳转路径、当前用户 | — |

等待策略：**只用显式等待** `WebDriverWait + expected_conditions`，全项目无 `time.sleep`；每条用例新开 `driver`（新 session）并在 `finally: d.quit()` 收尾 → 失败次数不累计、不触发 5 次锁号，断言失败也不会残留 Chrome 窗口。

## 已知限制 / 缺陷

1. **明文验证码是靶场简化**：登录页把验证码数字直接印在 `<code>` 里，所以脚本能 `p code` 读出来；生产系统是图片/短信/行为验证码，**不能照搬**，真实项目里要用测试环境万能码、关闭验证码或 mock。
2. **报告只留本地**：`report.html` 被 `.gitignore` 排除（体积大、可重生），仓库里放 `ui-report.png` 截图作证据；要看明细需本地重跑。
3. **单浏览器**：只在 Chrome 158 上跑过，未做多浏览器/无头模式兼容性验证。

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
7. **`driver.quit()` 没包 `try/finally`** —— 断言失败时 Chrome 窗口会残留（`first_ui.py` 的历史问题；12/23 起 `test_ui_login.py` 用 `yield driver` + `finally: d.quit()` 已解决）
8. **报告表格由页面脚本渲染** —— pytest-html 4.1.1 的行是打开后由 JS 填充的；截图/预览要等 1 秒再截，且窗口高度够（否则只截到表头，见 `ui-report.png` 1200×640 整页版）
9. **报告里的 `SSL handshake failed` / `DevTools listening` 噪音** —— Chrome 后台探测，忽略
10. **手敲常见笔误** —— `find_element` vs `find_elements`；`By.CSS_SELECTOR` 全大写且 `.msg` 别漏点；类属性名要和方法里用的名字一致（`ACCOUNT`/`CAPTCHA_CODE`）；`self` 别写成 `sefl`；同名 fixture 别写两遍还漏掉 `page`

## 跑法（3 行）

```bash
PY="G:/Desktop/instrument/Anaconda3/Anaconda3--python3.8.8/python.exe"
cd "G:/Users/henryz/WorkBuddy/软件测试求职/05_代码" && "$PY" login_demo.py                          # 终端 A 常驻：起靶场 8765
cd "G:/Users/henryz/WorkBuddy/软件测试求职/10_M4_UI自动化" && "$PY" -m pytest test_ui_login.py -v --html=report.html --self-contained-html   # 终端 B：6 passed + 出报告
```

单跑起步脚本：`"$PY" first_ui.py`；8 定位演示：`"$PY" locators_demo.py`。

## 目录约定（写之前先看）

- 靶场/被测页面：用 M3 的 `..\05_代码\` 里的登录靶场，**不要复制进本夹**
- 产物（报告 / 截图）进本夹；`.gitignore` 已排除 `report.html`、`__pycache__/`、`.pytest_cache/`
- 本文件保持更新：目录结构 / PO 分层说明 / 定位与等待策略 / 跑法 3 行 / 已知问题

## 不要把什么放这里

- 计划文档 → `..\01_计划文档\`
- 用例集 / 缺陷单 → `..\03_登录模块用例\`、`..\04_缺陷与实测\`
- 投递记录 → `..\02_投递\投递台账.csv`

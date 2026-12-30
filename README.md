# Learn by Building

![Learn by Building](showcase/cover.svg)

[English](README.en.md) · [架构、开发与路线图](DEVELOPMENT.md) · [自动测试](https://github.com/wenjun-uni/learn-by-building/actions/workflows/checks.yml) · [发布版本](https://github.com/wenjun-uni/learn-by-building/releases)

在本地工作台上把一个想法拆成需求、架构、可执行任务和验收证据，边实现边学习软件工程。

![Learn by Building · 示例画面](showcase/preview.png)

## 启动（Python 3.10+，无需 pip/npm 安装）
解压，打开终端，进入本文件所在目录。

Mac/Linux:
```sh
python3 app.py
```
Windows:
```powershell
py app.py
```
打开浏览器 http://127.0.0.1:8000 。停止服务按 Ctrl+C。端口冲突可用 `python3 app.py --port 8001`。
Mac 也可双击 `启动.command`（若系统不允许，使用终端命令）；Windows 双击 `启动.bat`。

## 第一次使用
创建项目 → 生成需求草稿 → 阅读与批准 → 生成架构草稿 → 阅读与批准 → 生成任务 → 复制指令到 Codex → 记录实际证据 → 导出 Markdown。
界面 EN / 中文 可切换。默认 Demo 模式是通用模板，不是真实 AI，补充反馈仅在 Live 模式生效。项目内容可选中文、英文或双语。

## 接入真实 AI（可选）
需要你自行获得一个合法可用、支持 OpenAI-compatible Chat Completions JSON 请求及文本响应的 HTTPS API 和模型 ID；不是 ChatGPT 订阅自动提供的凭证。真实服务尚未验证，可能产生费用。项目输入和已批准文档会发送给你配置的提供商；不要提交敏感内容。不要将密钥写入代码、Git 或聊天。

Mac/Linux (bash/zsh):
```sh
export LBB_MODE=live
export LBB_API_URL='替换成完整的 HTTPS chat completions 接口 URL'
export LBB_MODEL='替换成模型 ID'
read -rs LBB_API_KEY # 输入密钥后按回车（不会显示）
export LBB_API_KEY
python3 app.py
```
Windows PowerShell:
```powershell
$env:LBB_MODE='live'
$env:LBB_API_URL='替换成完整的 HTTPS chat completions 接口 URL'
$env:LBB_MODEL='替换成模型 ID'
$secret=Read-Host 'API Key' -AsSecureString
$env:LBB_API_KEY=[System.Net.NetworkCredential]::new('', $secret).Password
py app.py
```
停止程序并取消上述环境变量即可返回演示模式（默认）。真实接口不会自动重试。若超时，先查提供商账单和请求状态再决定重新生成。JSON 结构验证不能保证 AI 建议正确。

## 数据与限制
数据存于 `data/workspace.sqlite3`；停止应用后备份整个 data 目录。仅绑定 127.0.0.1。没有登录、账户隔离或公网部署保障；不要开放公网或运行多个实例指向同一个数据库。已批准的需求/设计在此版锁定；需要修改时创建新项目。任务状态是自报，不代表测试真的通过。没有自动执行 Codex、独立多 Agent、付费功能或项目删除功能。

## 测试
```sh
python3 -m unittest discover -s tests -v
```
浏览器测试（可选，需要 Playwright）：
```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/browser_test.py
```
运行结果见 `docs/TESTING.md`。

## 相关项目

[AXIOM](https://github.com/wenjun-uni/axiom-local) · [BuildLens](https://github.com/wenjun-uni/buildlens-research) · [作品目录](https://github.com/wenjun-uni/wenjun-uni)

## 许可范围

本项目的原创代码采用 [MIT 许可](LICENSE)。上游代码、第三方数据、素材和商标分别遵循原有条款。

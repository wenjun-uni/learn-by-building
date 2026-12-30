# Learn by Building · 开发指南

[使用说明](README.md) · [English](README.en.md)

## 运行路径

```mermaid
flowchart TD
    A["项目想法"] --> B["生成需求草稿"] --> C["批准需求"] --> D["生成设计草稿"] --> E["批准设计"]
    E --> F["任务列表"] --> G["手工记录证据"] --> H["导出 Markdown"]
    I["本地模板或可选外部服务"] --> B
    I --> D
    I --> F
```

`app.py` 通过 `generate` 和 `approve` 推进阶段，`update_task` 处理任务证据，`export_md` 生成导出文本。`static/app.js` 控制界面。演示模式与外部生成应分别测试，单元测试通过不能代替浏览器验收。设计取舍见[决策记录](docs/DECISIONS.md)。

## 怎样验证改动

1. 使用 Python 3.10 以上版本运行 `python3 -m unittest discover -s tests -v`，留意阶段限制、项目隔离和重复请求。
2. 在隔离的 Python 环境中依次执行 `python3 -m pip install playwright`、`python3 -m playwright install chromium` 和 `python3 tests/browser_test.py`，验收刷新、导出和界面语言切换。
3. 使用默认演示模式创建虚构项目，给任务录入证据，再核对导出的 Markdown。测试截图和数据库不应包含真实项目资料。

## 后续计划

- 允许从已批准的方案建立新版本并保留原验收记录。
- 为任务的自报状态增加可复查的证据来源字段。

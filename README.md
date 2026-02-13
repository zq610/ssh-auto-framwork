# SSH 自动化测试框架

## 功能
- 通过 SSH 批量执行 Linux 命令
- CSV 文件管理测试用例
- 失败自动重试 3 次
- 生成 HTML 测试报告

## 使用方法
1. 修改 `main.py` 里的账号密码
2. 编辑 `commands.csv` 添加用例
3. 运行 `python main.py`
4. 打开 `report.html` 查看结果
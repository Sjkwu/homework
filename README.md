# pwdcheck：小型开发任务与 Skill 试用

## 提交文件

- `.github/skills/small-code-change/SKILL.md`：个性化小型代码修改 Skill。
- `pwdcheck.py`、`test_pwdcheck.py`：密码强度检查实现和测试。
- `说明文档.docx`：作业说明。
- `evidence/01_key_interactions.md`、`evidence/02_test_results.txt`：本次实际交互摘要与检查结果。

## 使用说明

- 在 VS Code 打开项目根目录，进入 Copilot Chat 的 Agent 模式。
- 输入 /small-code-change，然后描述任务和验收标准。
- Skill 会先给出需求理解、文件范围和待确认问题；你确认后，它才开始修改。
- 修改后运行完整测试，并保存关键交互和实际测试输出。

例如：

```txt
/small-code-change

请为 pwdcheck 的密码黑名单检测明确大小写匹配规则并补充测试。
先检查相关代码和测试，列出需求理解、验收标准、拟修改文件和不修改范围。
遇到不确定的语义先问我；我确认前不要修改。
修改后运行完整测试，如实记录结果。
```

## 本地验证

```powershell
python -m pytest -v
```

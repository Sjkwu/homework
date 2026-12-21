# pwdcheck：本地密码评估器

`pwdcheck.py` 提供本地、启发式密码强度评估。`strength(password)` 保留
`weak`、`medium`、`strong` 三档结果；`assess_password(password)` 返回分数、
检查结果及可操作的改进建议。

评估只使用内置的少量常见口令黑名单、长度、数字和符号检查；不连接网络，
不保存或记录传入的口令。它不能替代泄露口令查询或更全面的安全策略。

## 本地验证

```powershell
python -m pytest -v
```

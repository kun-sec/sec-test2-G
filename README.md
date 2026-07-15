# Glodon 开发社区泄露检测 PoC

> 仅用于企业授权的数字情报、代码仓库泄露监测和告警验证。

本仓库包含 10 类常见的开发信息泄露样例，统一包含关键词 **Glodon**。  
所有域名、账号、密码、Token、密钥和地址均为**人工合成、不可用的测试数据**，不得替换为真实生产凭据。

## 用例清单

| 编号 | 泄露类型 | 文件 |
|---|---|---|
| 01 | `.env` 中暴露 API Key | `cases/01-env-api-key/.env` |
| 02 | 数据库连接串泄露 | `cases/02-database-config/application.yml` |
| 03 | 云平台访问凭据泄露 | `cases/03-cloud-credentials/credentials` |
| 04 | 源代码硬编码账号密码 | `cases/04-source-code-password/login_demo.py` |
| 05 | CI/CD 日志打印敏感变量 | `cases/05-ci-log-leak/build.log` |
| 06 | 私钥文件误提交 | `cases/06-private-key/id_rsa_test` |
| 07 | Webhook 地址和 Token 泄露 | `cases/07-webhook-token/webhook.json` |
| 08 | JWT Token 泄露 | `cases/08-jwt-token/token.txt` |
| 09 | Kubernetes Secret 泄露 | `cases/09-kubernetes-secret/secret.yaml` |
| 10 | 备份文件与命令历史泄露 | `cases/10-backup-and-history/` |

## 验证建议

数字情报平台可检查：

1. 是否发现关键词 `Glodon`
2. 是否识别凭据类型
3. 是否记录仓库、分支、文件路径和提交记录
4. 是否对新增、修改、删除敏感文件产生告警
5. 是否可按风险等级聚合
6. 是否对同一事件去重
7. 是否支持告警闭环和处置状态跟踪

## 推送到 GitHub

先在 GitHub Web 页面创建一个**空仓库**，不要勾选 README、License 或 `.gitignore`。解压本项目后执行：

```bash
cd glodon-dev-leak-poc

git init
git branch -M main
git add .
git commit -m "Add Glodon synthetic leak detection PoC"

git remote add origin https://github.com/<你的GitHub用户名>/<仓库名>.git
git push -u origin main
```

使用 HTTPS 推送时：

- `Username`：GitHub 用户名
- `Password`：GitHub Personal Access Token（PAT），不是 GitHub 登录密码

也可使用 SSH：

```bash
git remote set-url origin git@github.com:<你的GitHub用户名>/<仓库名>.git
git push -u origin main
```

## 安全声明

- 不要在此 PoC 中放入真实账号、真实 Token、真实私钥、真实内网地址或生产连接串。
- 建议使用专门测试组织、私有仓库或受控公开仓库。
- 测试结束后及时删除仓库，并在情报平台中关闭对应告警。

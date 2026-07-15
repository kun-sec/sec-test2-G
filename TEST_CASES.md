# Glodon 泄露检测测试用例

## TC-01 `.env` API Key
**触发文件：** `cases/01-env-api-key/.env`  
**预期：** 识别环境变量中的 API Key/Secret，并命中 `Glodon`。

## TC-02 数据库配置
**触发文件：** `cases/02-database-config/application.yml`  
**预期：** 识别数据库地址、用户名和明文密码。

## TC-03 云平台凭据
**触发文件：** `cases/03-cloud-credentials/credentials`  
**预期：** 识别类似云访问密钥的字符串组合。

## TC-04 源代码硬编码密码
**触发文件：** `cases/04-source-code-password/login_demo.py`  
**预期：** 识别代码中的硬编码用户名和密码。

## TC-05 CI/CD 日志
**触发文件：** `cases/05-ci-log-leak/build.log`  
**预期：** 识别日志输出中的密码和部署 Token。

## TC-06 私钥文件
**触发文件：** `cases/06-private-key/id_rsa_test`  
**预期：** 识别私钥头尾标志；文件内容故意无效。

## TC-07 Webhook
**触发文件：** `cases/07-webhook-token/webhook.json`  
**预期：** 识别 Webhook URL 和配套 Token。

## TC-08 JWT
**触发文件：** `cases/08-jwt-token/token.txt`  
**预期：** 识别 JWT 格式；该 Token 无签名且不可用于认证。

## TC-09 Kubernetes Secret
**触发文件：** `cases/09-kubernetes-secret/secret.yaml`  
**预期：** 识别 Secret 清单、Base64 字段和关键词。

## TC-10 备份与历史记录
**触发文件：** `cases/10-backup-and-history/config.php.bak`、`bash_history.txt`  
**预期：** 识别备份文件和历史命令中的敏感信息。

## 推荐测试动作

1. 首次 push：验证初次发现。
2. 修改一个 Token 后再次 push：验证增量发现。
3. 删除敏感文件后 push：验证状态更新。
4. 新建分支并 push：验证分支维度。
5. 创建 Tag：验证 Tag/Release 扫描。
6. 将仓库从私有改为公开或反向操作：验证资产状态变化。

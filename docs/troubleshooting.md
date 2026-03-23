# 🔧 常见错误解决方案

## ❌ 错误：'Authorization: Bearer' is not a valid HTTP header field name

### 问题原因

HTTP请求头格式配置错误。您可能将 `Authorization: Bearer` 整体写在了 Key 字段中。

### 正确配置

在 Headers 标签中：

```
┌─────────────────┬──────────────────────────────┐
│ Key             │ Value                         │
├─────────────────┼──────────────────────────────┤
│ Authorization   │ Bearer YOUR_TOKEN_HERE        │
└─────────────────┴──────────────────────────────┘
```

**关键点**：
- ✅ Key 字段只填：`Authorization`
- ✅ Value 字段填：`Bearer YOUR_TOKEN`（Bearer后有空格）
- ❌ 不要在 Key 字段写 `Authorization: Bearer`

---

## 🔍 Hoppscotch 完整配置步骤

### 1. 配置请求基本信息

```
方法：POST
URL：https://r9mmbvnzg3.coze.site/stream_run
```

### 2. 配置 Headers

点击 Headers 标签，添加两个请求头：

| Key | Value | 说明 |
|-----|-------|------|
| Authorization | Bearer YOUR_TOKEN | 替换YOUR_TOKEN为实际Token |
| Content-Type | application/json | 固定值 |

### 3. 配置 Body

点击 Body 标签：

1. Content Type 选择：`application/json`
2. 粘贴以下内容：

```json
{
  "content": {
    "query": {
      "prompt": [
        {
          "type": "text",
          "content": {
            "text": "人工智能在医疗领域的应用现状"
          }
        }
      ]
    }
  },
  "type": "query",
  "session_id": "test001",
  "project_id": 7620342033286283299
}
```

### 4. 发送请求

点击 Send 按钮，等待1-3分钟查看结果。

---

## ❓ 其他常见错误

### 错误1：401 Unauthorized

**原因**：Token无效或已过期

**解决**：
1. 重新获取Token
2. 确认Token没有多余空格
3. 确认格式：`Bearer YOUR_TOKEN`（Bearer后有空格）

---

### 错误2：400 Bad Request

**原因**：请求体格式错误

**解决**：
1. 检查JSON格式是否正确
2. 检查必填字段是否都有
3. 使用JSON格式化工具验证

---

### 错误3：CORS Error

**原因**：跨域限制

**解决**：
1. 在 Hoppscotch 中切换到 Proxy 或 Agent 模式
2. 或使用命令行 curl 测试

---

### 错误4：Timeout

**原因**：请求超时

**解决**：
1. 这是正常的，系统需要1-3分钟
2. 等待更长时间
3. 如果超过5分钟，重新发送请求

---

## 🎯 配置检查清单

发送前请确认：

### Headers 标签
- [ ] Authorization 格式正确（Key: Authorization, Value: Bearer YOUR_TOKEN）
- [ ] Content-Type 设置为 application/json
- [ ] Token 已替换且没有多余空格

### Body 标签
- [ ] Content Type 选择了 application/json
- [ ] JSON 内容已粘贴
- [ ] JSON 格式正确（无语法错误）

### 请求设置
- [ ] 方法为 POST
- [ ] URL 正确：https://r9mmbvnzg3.coze.site/stream_run

---

## 💡 调试技巧

### 1. 使用浏览器开发者工具

按 F12 打开开发者工具：
- Network 标签查看请求详情
- Console 标签查看错误信息

### 2. 使用 curl 命令测试

如果 Hoppscotch 有问题，可以用 curl 测试：

```bash
curl -X POST "https://r9mmbvnzg3.coze.site/stream_run" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "content": {
      "query": {
        "prompt": [{
          "type": "text",
          "content": {"text": "测试"}
        }]
      }
    },
    "type": "query",
    "session_id": "test001",
    "project_id": 7620342033286283299
  }'
```

### 3. 检查 Token 格式

Token 通常格式为：`yjh-` 或 `Bearer ` 开头

如果不确定，可以：
1. 重新获取Token
2. 复制完整Token（不要遗漏任何字符）

---

## 📞 还需要帮助？

如果按照上述步骤仍有问题：

1. 截图您的 Headers 配置
2. 提供完整的错误信息
3. 我会为您提供针对性的解决方案

祝您使用顺利！🎉

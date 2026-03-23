# 🚀 快速开始指南（超详细版）

## 📍 您当前的状态

您看到的是部署成功的页面，API地址是：
```
https://r9mmbvnzg3.coze.site/stream_run
```

---

## 第1步：获取API Token ⭐

在您看到的页面上：

1. 找到 **"Header"** 区域
2. 点击右侧的 **"API Token"** 按钮
3. 会弹出一个Token（类似：`yjh-abc123xyz...`）
4. **复制这个Token**，稍后会用到

---

## 第2步：准备请求

### 方法A：使用在线工具（最简单）⭐⭐⭐

**推荐工具**：
1. **Postman**（需下载）：https://www.postman.com/downloads/
2. **Hoppscotch**（在线）：https://hoppscotch.io/

**使用Hoppscotch在线测试**：
1. 打开 https://hoppscotch.io/
2. 选择 `POST` 方法
3. 输入URL：`https://r9mmbvnzg3.coze.site/stream_run`
4. 点击 `Headers` 标签，添加：
   - Key: `Authorization`
   - Value: `Bearer YOUR_TOKEN`（替换YOUR_TOKEN为您的实际Token）
   - Key: `Content-Type`
   - Value: `application/json`
5. 点击 `Body` 标签，选择 `raw` → `JSON`，粘贴以下内容：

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

6. 点击 **Send** 按钮
7. 查看右侧返回的研究报告

---

### 方法B：使用curl命令（适合开发者）

**Mac/Linux/Windows Git Bash**：

```bash
# 1. 将下面的 YOUR_TOKEN 替换为您的实际Token
# 2. 复制整个命令到终端运行

curl --location --request POST "https://r9mmbvnzg3.coze.site/stream_run" \
  --header "Authorization: Bearer YOUR_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{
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
  }'
```

**Windows PowerShell**：

```powershell
# 1. 将 YOUR_TOKEN 替换为实际Token
# 2. 在PowerShell中运行

$headers = @{
    "Authorization" = "Bearer YOUR_TOKEN"
    "Content-Type" = "application/json"
}

$body = @{
    content = @{
        query = @{
            prompt = @(
                @{
                    type = "text"
                    content = @{
                        text = "人工智能在医疗领域的应用现状"
                    }
                }
            )
        }
    }
    type = "query"
    session_id = "test001"
    project_id = 7620342033286283299
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "https://r9mmbvnzg3.coze.site/stream_run" -Method POST -Headers $headers -Body $body
```

---

### 方法C：使用Python代码

```python
import requests

# 1. 替换 YOUR_TOKEN 为您的实际Token
API_TOKEN = "YOUR_TOKEN"
API_URL = "https://r9mmbvnzg3.coze.site/stream_run"

# 2. 构造请求
headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}

payload = {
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

# 3. 发送请求
print("🔬 正在进行研究，请稍候...")
response = requests.post(API_URL, headers=headers, json=payload, stream=True)

# 4. 获取结果
for line in response.iter_lines():
    if line:
        print(line.decode('utf-8'))
```

---

## 第3步：查看结果

系统会返回类似以下的结果：

```
✅ 信息搜集Agent完成数据收集
✅ 分析Agent完成数据分析
✅ 批判Agent完成审查
✅ 综合Agent生成最终报告

# 研究报告：人工智能在医疗领域的应用现状

## 执行摘要
...

## 核心发现
1. ...
2. ...

## 建议
...
```

---

## 🎯 可用的研究主题示例

您可以将请求中的 `text` 字段替换为以下主题：

### 科技类：
- "人工智能在教育领域的应用现状"
- "量子计算的发展现状与技术突破"
- "区块链技术在供应链金融中的应用"
- "元宇宙产业发展前景分析"

### 行业类：
- "新能源汽车产业发展现状"
- "光伏产业发展趋势研究"
- "半导体产业发展现状与挑战"

### 应用类：
- "大数据技术在智慧城市中的应用"
- "物联网技术在农业领域的应用"
- "5G技术在工业互联网中的应用"

---

## ⚠️ 常见问题

### Q1: 提示"Unauthorized"错误？
**A**: 检查以下几点：
1. API Token是否正确复制
2. Authorization header格式是否为：`Bearer YOUR_TOKEN`（注意Bearer后面有空格）
3. Token是否已过期

### Q2: 没有返回结果？
**A**: 
1. 检查网络连接
2. 确认URL是否正确：`https://r9mmbvnzg3.coze.site/stream_run`
3. 检查请求体JSON格式是否正确

### Q3: 返回结果很慢？
**A**: 正常现象！系统需要：
- 搜集多个来源的数据
- 进行深度分析
- 批判性审查
- 可能需要迭代改进

通常需要 **1-3分钟** 完成。

---

## 🎮 一键测试脚本

如果您熟悉命令行，可以使用我们提供的测试脚本：

```bash
# 1. 下载脚本
# （已为您创建在项目根目录：quick_test.sh）

# 2. 编辑脚本，替换 YOUR_TOKEN
nano quick_test.sh

# 3. 运行测试
bash quick_test.sh
```

---

## 📞 还需要帮助？

如果按照上述步骤仍有问题，请提供：
1. 您使用的具体方法（curl/Python/在线工具）
2. 遇到的具体错误信息
3. 我会为您提供针对性的解决方案

---

## ✅ 成功标志

当您看到类似以下输出时，说明成功了：

```json
{
  "status": "completed",
  "final_report": "# 研究报告：人工智能在医疗领域的应用现状...",
  "iteration_count": 2
}
```

恭喜！您已经成功使用了多Agent协作研究系统！🎉

# 🎯 3分钟快速上手 - 图解指南

## 📍 您现在的位置：部署成功页面

```
┌─────────────────────────────────────────────────────────┐
│                    部署成功 ✅                           │
│                                                         │
│  接下来只需要 3 步，即可使用研究系统                      │
└─────────────────────────────────────────────────────────┘
```

---

## 第1步：获取Token（30秒）

### 在您看到的页面上：

```
┌────────────────────────────────────────┐
│  Header                                │
│  ├─ API Token*  [API Token 按钮] ← 点这里│
│  │   说明：通过API Token进行鉴权        │
│  │   示例：yjh*******                   │
└────────────────────────────────────────┘
         ↓ 点击后
┌────────────────────────────────────────┐
│  弹出窗口显示完整Token                   │
│  例如：yjh-abc123xyz456...              │
│                                        │
│  [复制] 按钮 ← 点击复制                  │
└────────────────────────────────────────┘
```

**⚠️ 重要**：复制完整的Token，不要只复制部分

---

## 第2步：选择您的使用方式（30秒）

### 🌟 推荐：在线工具（最简单，无需安装）

**Hoppscotch（在线API测试工具）**

1️⃣ 打开网站：https://hoppscotch.io/

2️⃣ 配置请求：

```
┌─────────────────────────────────────────────┐
│ [POST ▼]  [输入URL框]                        │
│           https://r9mmbvnzg3.coze.site/stream_run │
└─────────────────────────────────────────────┘

↓ 点击 Headers 标签

┌─────────────────────────────────────────────┐
│ Authorization | Bearer YOUR_TOKEN | [删除]    │
│ Content-Type  | application/json   | [删除]  │
└─────────────────────────────────────────────┘
  ↑ 替换 YOUR_TOKEN 为您的实际Token

↓ 点击 Body 标签 → 选择 raw → JSON

┌─────────────────────────────────────────────┐
│ {                                           │
│   "content": {                              │
│     "query": {                              │
│       "prompt": [{                          │
│         "type": "text",                     │
│         "content": {                        │
│           "text": "人工智能在医疗领域"  ← 改这里│
│         }                                   │
│       }]                                    │
│     }                                       │
│   },                                        │
│   "type": "query",                          │
│   "session_id": "test001",                  │
│   "project_id": 7620342033286283299         │
│ }                                           │
└─────────────────────────────────────────────┘

↓ 点击 Send 按钮

等待 1-3 分钟...

↓ 查看右侧响应

┌─────────────────────────────────────────────┐
│ 研究报告内容...                              │
│ # 研究报告：人工智能在医疗领域               │
│                                             │
│ ## 执行摘要                                 │
│ ...                                         │
└─────────────────────────────────────────────┘
```

---

### 💻 方法2：使用终端命令

**适用人群**：Mac/Linux用户，或Windows Git Bash用户

```bash
# 复制以下命令到终端

# 替换 YOUR_TOKEN 为您的实际Token
curl -X POST "https://r9mmbvnzg3.coze.site/stream_run" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "content": {
      "query": {
        "prompt": [{
          "type": "text",
          "content": {"text": "人工智能在医疗领域"}
        }]
      }
    },
    "type": "query",
    "session_id": "test001",
    "project_id": 7620342033286283299
  }'
```

---

### 🐍 方法3：Python代码

**适用人群**：Python开发者

```python
# 安装依赖（如果还没安装）
# pip install requests

import requests

# 替换 YOUR_TOKEN
TOKEN = "YOUR_TOKEN"

response = requests.post(
    "https://r9mmbvnzg3.coze.site/stream_run",
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    },
    json={
        "content": {
            "query": {
                "prompt": [{
                    "type": "text",
                    "content": {"text": "人工智能在医疗领域"}
                }]
            }
        },
        "type": "query",
        "session_id": "test001",
        "project_id": 7620342033286283299
    },
    stream=True
)

# 打印结果
for line in response.iter_lines():
    if line:
        print(line.decode('utf-8'))
```

---

## 第3步：查看结果（1-3分钟）

### 系统工作流程：

```
用户输入主题
    ↓
🔍 信息搜集Agent
    ├─ 搜索相关文献
    ├─ 收集数据
    └─ 评估数据质量
    ↓
📊 分析Agent
    ├─ 深度分析
    ├─ 趋势预测
    └─ 提取洞察
    ↓
🔎 批判Agent
    ├─ 找逻辑漏洞
    ├─ 识别数据偏差
    └─ 给出评分（1-10分）
    ↓
评分 >= 7？
    ├─ 是 → 📑 生成报告
    └─ 否 → 返回改进（最多3轮）
    ↓
📄 最终研究报告
```

### 输出示例：

```json
{
  "status": "completed",
  "research_topic": "人工智能在医疗领域",
  "iteration_count": 2,
  "final_report": "
# 研究报告：人工智能在医疗领域

## 执行摘要
本报告分析了人工智能在医疗领域的应用现状...

## 核心发现
1. 医疗AI市场规模持续增长...
2. 主要应用场景包括...

## 趋势预测
未来5年...

## 建议
...
  "
}
```

---

## 🎯 现在就开始！

### 最快的方法：

1. **获取Token**（点击页面上的"API Token"按钮）
2. **打开** https://hoppscotch.io/
3. **粘贴**上面的请求配置
4. **点击Send**
5. **等待**1-3分钟
6. **查看**研究报告

---

## ❓ 遇到问题？

### 问题1：Token在哪里？
**答**：在您看到的部署页面上，Header区域，点击"API Token"按钮

### 问题2：请求格式错误？
**答**：确保：
- Authorization格式：`Bearer YOUR_TOKEN`（Bearer后有空格）
- Content-Type：`application/json`
- JSON格式正确（注意引号、逗号）

### 问题3：没有返回结果？
**答**：正常情况下需要1-3分钟，因为系统需要：
- 搜索多个来源
- 深度分析
- 批判审查
- 可能迭代改进

---

## 🎉 成功标志

看到以下任一内容，说明成功了：
- 返回研究报告（Markdown格式）
- `status: "completed"`
- 包含"核心发现"、"趋势预测"等内容

**恭喜！您已经成功使用了多Agent协作研究系统！** 🚀

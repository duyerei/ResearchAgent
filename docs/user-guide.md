# 🎯 多Agent协作研究系统 - 使用指南

## 📋 目录

1. [快速开始](#快速开始)
2. [API调用方式](#api调用方式)
3. [输入格式说明](#输入格式说明)
4. [输出结果说明](#输出结果说明)
5. [使用示例](#使用示例)
6. [常见问题](#常见问题)

---

## 🚀 快速开始

### 系统已部署成功后，您可以通过以下方式使用：

1. **Web界面** - 如果您有前端界面，直接输入研究主题即可
2. **API调用** - 通过HTTP接口调用
3. **命令行** - 通过curl或Postman等工具测试

---

## 🌐 API调用方式

### 方式1：流式调用（推荐）

**适合场景**：需要实时查看研究过程和结果

```bash
POST http://localhost:5000/stream_run
Content-Type: application/json

{
  "messages": [
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "人工智能在医疗领域的应用现状与未来趋势"
        }
      ]
    }
  ]
}
```

**curl命令示例**：
```bash
curl -X POST http://localhost:5000/stream_run \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{
      "role": "user",
      "content": [{
        "type": "text",
        "text": "人工智能在医疗领域的应用现状与未来趋势"
      }]
    }]
  }'
```

### 方式2：同步调用

**适合场景**：需要一次性获取完整结果

```bash
POST http://localhost:5000/run
Content-Type: application/json

{
  "messages": [
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "量子计算的发展现状与技术突破"
        }
      ]
    }
  ]
}
```

**curl命令示例**：
```bash
curl -X POST http://localhost:5000/run \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{
      "role": "user",
      "content": [{
        "type": "text",
        "text": "量子计算的发展现状与技术突破"
      }]
    }]
  }'
```

---

## 📝 输入格式说明

### 基本格式

```json
{
  "messages": [
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "您的研究主题或问题"
        }
      ]
    }
  ]
}
```

### 字段说明

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `messages` | Array | ✅ | 消息列表，包含用户输入 |
| `role` | String | ✅ | 固定为 "user" |
| `content` | Array | ✅ | 内容数组，支持多模态 |
| `type` | String | ✅ | 内容类型，目前支持 "text" |
| `text` | String | ✅ | 您的研究主题或问题 |

### 输入建议

✅ **好的输入示例**：
- "人工智能在医疗领域的应用现状与未来趋势"
- "新能源汽车产业发展现状及技术路线分析"
- "区块链技术在供应链金融中的应用研究"
- "碳中和目标下的新能源政策效果评估"

❌ **不推荐的输入**：
- "你好"（太简单）
- "今天天气"（不需要深度研究）
- 单个词语（缺少上下文）

---

## 📊 输出结果说明

### 流式输出（SSE格式）

系统会实时输出各个Agent的工作状态：

```
event: message
data: {"status": "ongoing", "agent": "collector", "message": "🔍 信息搜集Agent开始工作"}

event: message
data: {"status": "ongoing", "agent": "analyst", "message": "📊 分析Agent开始工作"}

event: message
data: {"status": "ongoing", "agent": "critique", "message": "🔎 批判Agent完成审查", "score": 7}

event: message
data: {"status": "completed", "final_report": "研究报告内容..."}
```

### 最终输出结构

```json
{
  "status": "completed",
  "research_topic": "人工智能在医疗领域的应用现状与未来趋势",
  "iteration_count": 2,
  "final_report": "# 研究报告\n\n## 执行摘要\n...",
  "feedback_history": [
    {
      "agent": "critique",
      "type": "critical_issue",
      "score": 6,
      "content": "样本量不足..."
    }
  ],
  "decision_history": [
    "迭代#1 - 信息搜集Agent完成数据收集",
    "迭代#1 - 分析Agent完成数据分析",
    "迭代#1 - 批判Agent完成审查，评分6/10"
  ]
}
```

### 报告内容结构

最终报告包含以下部分：

```markdown
# 研究报告：[研究主题]

## 执行摘要
（200字以内的核心结论）

## 一、研究背景与目的

## 二、数据来源与方法
- 数据来源
- 样本规模
- 分析方法

## 三、核心发现
### 3.1 主要发现
### 3.2 趋势预测
### 3.3 关键洞察

## 四、局限性说明

## 五、建议与展望

## 六、参考文献
```

---

## 💡 使用示例

### 示例1：研究AI医疗应用

**请求**：
```bash
curl -X POST http://localhost:5000/stream_run \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{
      "role": "user",
      "content": [{
        "type": "text",
        "text": "人工智能在医疗领域的应用现状与未来趋势"
      }]
    }]
  }'
```

**预期输出**：
- 系统会自动搜集相关资料
- 进行深度分析
- 批判性审查
- 可能进行多轮迭代改进
- 最终生成完整的研究报告

**执行过程**：
```
🔍 信息搜集Agent - 迭代 #1
✅ 数据收集完成 - 质量评分: 7/10
   收集了 12 条数据

📊 分析Agent - 迭代 #1
✅ 分析完成 - 置信度: 0.8

🔎 批判Agent - 迭代 #1
✅ 批判完成 - 评分: 6/10
   反馈类型: critical_issue
   目标Agent: collector

👤 用户代理人Agent - 迭代 #1
🟡 发现关键问题，需要迭代改进

🔍 信息搜集Agent - 迭代 #2
✅ 数据收集完成 - 质量评分: 8/10

📊 分析Agent - 迭代 #2
✅ 分析完成 - 置信度: 0.85

🔎 批判Agent - 迭代 #2
✅ 批判完成 - 评分: 7/10
   反馈类型: optimization_suggestion

📑 综合Agent - 迭代 #2
✅ 报告生成完成

✅ 研究完成
最终状态: completed
总迭代次数: 2
反馈次数: 2
```

### 示例2：研究新能源发展

**请求**：
```bash
curl -X POST http://localhost:5000/stream_run \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{
      "role": "user",
      "content": [{
        "type": "text",
        "text": "新能源汽车产业发展现状及技术路线分析"
      }]
    }]
  }'
```

### 示例3：研究区块链应用

**请求**：
```bash
curl -X POST http://localhost:5000/stream_run \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{
      "role": "user",
      "content": [{
        "type": "text",
        "text": "区块链技术在供应链金融中的应用研究"
      }]
    }]
  }'
```

---

## 🎮 高级用法

### 1. 指定最大迭代次数

默认最大迭代次数为3次。系统会自动根据质量判断是否需要迭代。

### 2. 查看决策历史

每个研究请求都会返回 `decision_history`，记录了完整的决策过程：

```json
{
  "decision_history": [
    "迭代#1 - 信息搜集Agent完成数据收集，置信度0.7",
    "迭代#1 - 分析Agent完成数据分析，置信度0.8",
    "迭代#1 - 批判Agent完成审查，评分6/10，类型critical_issue",
    "迭代#1 - 发现关键问题，需要迭代改进 (目标: collector)",
    "迭代#2 - 信息搜集Agent完成数据收集，置信度0.8",
    "迭代#2 - 分析Agent完成数据分析，置信度0.85",
    "迭代#2 - 批判Agent完成审查，评分7/10，类型optimization_suggestion",
    "迭代#2 - 综合Agent生成最终报告"
  ]
}
```

### 3. 查看反馈历史

`feedback_history` 记录了批判Agent的每次反馈：

```json
{
  "feedback_history": [
    {
      "agent": "critique",
      "type": "critical_issue",
      "score": 6,
      "content": "存在数据偏差...",
      "target_agent": "collector",
      "timestamp": "2024-01-15T10:30:00"
    }
  ]
}
```

---

## 🔧 测试工具

### 使用Postman测试

1. 打开Postman
2. 创建新请求：POST `http://localhost:5000/stream_run`
3. Headers: `Content-Type: application/json`
4. Body: 选择 `raw` -> `JSON`，粘贴请求内容
5. 点击 Send

### 使用Python测试

```python
import requests
import json

url = "http://localhost:5000/stream_run"

payload = {
    "messages": [{
        "role": "user",
        "content": [{
            "type": "text",
            "text": "人工智能在医疗领域的应用现状与未来趋势"
        }]
    }]
}

# 流式调用
response = requests.post(url, json=payload, stream=True)
for line in response.iter_lines():
    if line:
        print(line.decode('utf-8'))

# 或一次性调用
url_sync = "http://localhost:5000/run"
response = requests.post(url_sync, json=payload)
result = response.json()
print(result['final_report'])
```

---

## ❓ 常见问题

### Q1: 调用后没有响应？

**A**: 检查以下几点：
1. 确认服务是否启动：访问 `http://localhost:5000/health`
2. 检查端口是否正确
3. 查看日志：`tail -f /app/work/logs/bypass/app.log`

### Q2: 返回错误怎么办？

**A**: 查看错误信息：
```json
{
  "error_code": "XXX",
  "error_message": "具体错误信息",
  "stack_trace": "堆栈信息"
}
```

常见错误：
- `400`: 请求格式错误，检查JSON格式
- `500`: 服务器内部错误，查看日志

### Q3: 如何判断研究是否完成？

**A**: 查看输出中的 `status` 字段：
- `ongoing`: 进行中
- `completed`: 已完成
- `failed`: 失败

### Q4: 可以同时发送多个请求吗？

**A**: 可以，系统支持并发请求。每个请求有独立的 `run_id`。

### Q5: 研究时间一般多长？

**A**: 取决于：
- 研究主题的复杂度
- 迭代次数（1-3次）
- 网络搜索速度

通常一个完整研究需要 **1-3分钟**。

### Q6: 如何获取更好的研究结果？

**A**: 建议：
1. 输入明确、具体的研究主题
2. 主题不要太宽泛（如"AI"）或太窄（如"某个具体产品"）
3. 可以包含时间范围（如"2023-2024年"）
4. 可以指定研究方向（如"技术路线"、"市场现状"等）

---

## 📞 获取帮助

如果遇到问题：

1. **查看日志**：
   ```bash
   tail -f /app/work/logs/bypass/app.log
   ```

2. **检查服务状态**：
   ```bash
   curl http://localhost:5000/health
   ```

3. **重新启动服务**：
   ```bash
   # 如果使用 systemd
   sudo systemctl restart your-service
   
   # 如果使用 Docker
   docker restart your-container
   ```

---

## 🎉 开始使用

现在您可以：

1. **测试API**：
   ```bash
   curl -X POST http://localhost:5000/stream_run \
     -H "Content-Type: application/json" \
     -d '{"messages":[{"role":"user","content":[{"type":"text","text":"测试主题"}]}]}'
   ```

2. **查看可视化**：
   ```bash
   python scripts/visualize_agents.py
   ```

3. **阅读文档**：
   - 架构文档：`docs/agent-architecture.md`
   - 代码导出：`/tmp/research_agent_code.txt`

祝您使用愉快！🚀

# 🤖 复杂问题研究系统 - Agent架构文档

## 📊 系统架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                     复杂问题研究系统                               │
└─────────────────────────────────────────────────────────────────┘
                              ↓
        ┌─────────────────────────────────────────┐
        │     🔍 信息搜集Agent (Information Collector)    │
        │  - 多源检索相关文献、数据                      │
        │  - 使用联网搜索工具                           │
        │  - 数据质量评估（1-10分）                      │
        └─────────────────────────────────────────┘
                              ↓
        ┌─────────────────────────────────────────┐
        │        📊 分析Agent (Analyst)                │
        │  - 深度数据分析                              │
        │  - 趋势预测                                  │
        │  - 关键洞察提取                              │
        │  - 置信度评估                                │
        └─────────────────────────────────────────┘
                              ↓
        ┌─────────────────────────────────────────┐
        │        🔎 批判Agent (Critic)                 │
        │  - 找出逻辑漏洞                              │
        │  - 识别数据偏差                              │
        │  - 验证因果关系                              │
        │  - 输出反馈类型和评分                         │
        └─────────────────────────────────────────┘
                              ↓
        ┌─────────────────────────────────────────┐
        │     👤 用户代理人Agent (User Proxy)           │
        │  - 判断是否需要人工介入                       │
        │  - 根据用户反馈调整方向                       │
        │  - 控制迭代流程                              │
        └─────────────────────────────────────────┘
                              ↓
                    ┌─────────┴─────────┐
                    │   条件路由决策      │
                    └─────────┬─────────┘
                              │
            ┌─────────────────┼─────────────────┐
            ↓                 ↓                 ↓
    ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
    │  继续迭代      │  │  进入综合      │  │   结束        │
    │  (continue)   │  │  (synthesize) │  │   (end)      │
    └──────────────┘  └──────────────┘  └──────────────┘
            │                 │
            ↓                 ↓
    返回信息搜集/分析    ┌─────────────────┐
                        │ 📑 综合Agent      │
                        │  (Synthesis)     │
                        │ - 整合多方观点    │
                        │ - 生成最终报告    │
                        └─────────────────┘
                              ↓
                        ┌─────────────────┐
                        │   最终研究报告    │
                        └─────────────────┘
```

---

## 🔧 Agent详细配置

### 1. 🔍 信息搜集Agent (Information Collector)

**职责**：多源检索相关文献、数据

**配置信息**：
```json
{
  "agent_name": "information_collector",
  "model": "doubao-seed-1-8-251228",
  "temperature": 0.3,
  "tools": ["web_search"],
  "capabilities": [
    "联网搜索（多角度检索）",
    "数据质量评估（1-10分）",
    "来源可信度验证",
    "数据去重和整理"
  ],
  "search_queries": [
    "{topic} 最新研究",
    "{topic} 数据统计",
    "{topic} 专家观点",
    "{topic} 案例"
  ]
}
```

**输出字段**：
- `collection_output`: 收集的数据摘要
- `confidence`: 数据质量置信度
- `quality_score`: 质量评分（1-10）

---

### 2. 📊 分析Agent (Analyst)

**职责**：对数据进行深度分析、趋势预测

**配置信息**：
```json
{
  "agent_name": "analyst",
  "model": "doubao-seed-2-0-pro-260215",
  "temperature": 0.3,
  "capabilities": [
    "核心发现提取",
    "趋势预测",
    "关键洞察分析",
    "数据支撑验证",
    "置信度评估"
  ],
  "analysis_structure": [
    "1. 核心发现（3-5个）",
    "2. 趋势预测",
    "3. 关键洞察",
    "4. 数据支撑",
    "5. 置信度评估（0-1）"
  ]
}
```

**输出字段**：
- `analysis_output`: 分析报告
- `confidence`: 分析置信度
- `iteration`: 当前迭代次数

---

### 3. 🔎 批判Agent (Critic)

**职责**：找出分析中的逻辑漏洞、数据偏差

**配置信息**：
```json
{
  "agent_name": "critique",
  "model": "doubao-seed-2-0-pro-260215",
  "temperature": 0.5,
  "capabilities": [
    "逻辑漏洞检测",
    "数据偏差识别",
    "因果关系验证",
    "忽视因素发现",
    "改进建议输出"
  ],
  "feedback_types": {
    "fatal_error": "致命错误 - 立即终止并返工",
    "critical_issue": "关键问题 - 触发迭代改进",
    "optimization_suggestion": "优化建议 - 记录但不阻塞"
  },
  "scoring_criteria": {
    "10": "完美无缺",
    "7-9": "基本合格，可进入综合",
    "4-6": "存在关键问题，需要迭代",
    "1-3": "严重问题，需要重新分析"
  }
}
```

**输出字段**：
- `critique_output`: 批判性审查结果
- `feedback_type`: 反馈类型
- `score`: 评分（1-10）
- `target_agent`: 目标Agent（collector/analyst/none）

---

### 4. 👤 用户代理人Agent (User Proxy)

**职责**：根据用户反馈调整研究方向

**配置信息**：
```json
{
  "agent_name": "user_proxy",
  "model": "doubao-seed-1-8-251228",
  "temperature": 0.3,
  "capabilities": [
    "用户反馈处理",
    "人工介入判断",
    "迭代控制",
    "决策路由"
  ],
  "intervention_triggers": [
    "达到最大迭代次数",
    "存在致命错误",
    "研究结果不完善"
  ]
}
```

**决策逻辑**：
- `continue`: 继续迭代（返回collector或analyst）
- `synthesize`: 进入综合阶段
- `end`: 直接结束

---

### 5. 📑 综合Agent (Synthesis)

**职责**：整合多方观点，生成最终报告

**配置信息**：
```json
{
  "agent_name": "synthesis",
  "model": "doubao-seed-2-0-pro-260215",
  "temperature": 0.3,
  "capabilities": [
    "多方观点整合",
    "最终报告生成",
    "局限性说明",
    "参考文献整理"
  ],
  "report_structure": [
    "1. 执行摘要（200字以内）",
    "2. 研究背景与目的",
    "3. 数据来源与方法",
    "4. 核心发现",
    "5. 局限性说明",
    "6. 建议与展望",
    "7. 参考文献"
  ]
}
```

**输出字段**：
- `final_report`: 最终研究报告
- `status`: 完成状态（completed）

---

## 🔄 反馈循环机制

### 反馈类型权重

| 反馈类型 | 权重 | 处理方式 | 示例 |
|---------|------|---------|------|
| 🔴 **fatal_error** | 最高 | 立即终止并返工 | 数据来源造假、逻辑严重错误 |
| 🟡 **critical_issue** | 高 | 触发迭代改进 | 样本量不足、数据偏差 |
| 🟢 **optimization_suggestion** | 低 | 记录但不阻塞 | 文案润色、格式优化 |

### 迭代控制规则

```python
# 评分阈值判断
if score >= 7:
    return "synthesize"  # 进入综合阶段
elif score < 7 and iteration_count < max_iterations:
    return "continue"    # 继续迭代
else:
    return "synthesize"  # 强制进入综合
```

**最大迭代次数**：3轮（可配置）

---

## 📈 状态流转

### 状态结构（ResearchState）

```typescript
{
  // 输入
  messages: Message[],              // 用户消息
  research_topic: string,           // 研究主题
  user_feedback: string,            // 用户反馈
  
  // Agent输出
  collection_output: AgentOutput,   // 信息搜集结果
  analysis_output: AgentOutput,     // 分析结果
  critique_output: AgentOutput,     // 批判结果
  synthesis_output: AgentOutput,    // 综合结果
  
  // 反馈与控制
  feedback_history: FeedbackItem[], // 反馈历史
  iteration_count: number,          // 当前迭代次数
  max_iterations: number,           // 最大迭代次数
  decision_history: string[],       // 决策历史
  
  // 输出
  final_report: string,             // 最终报告
  status: "ongoing" | "completed" | "failed"
}
```

---

## 🛠️ 可视化查看方式

### 方法1：使用 LangGraph Studio（推荐）

```bash
# 安装 LangGraph CLI
pip install langgraph-cli

# 在项目根目录运行
langgraph dev

# 打开浏览器访问
# http://localhost:8123
```

### 方法2：生成 Mermaid 图

在代码中添加：

```python
from IPython.display import Image, display

graph = build_agent()
display(Image(graph.get_graph().draw_mermaid_png()))
```

### 方法3：打印 ASCII 图

```python
graph = build_agent()
print(graph.get_graph().draw_ascii())
```

输出示例：
```
           ┌────────────┐          
           │ __start__  │          
           └─────┬──────┘          
                 │                  
                 ▼                  
        ┌────────────────┐          
        │   collector    │          
        └───────┬────────┘          
                │                    
                ▼                    
        ┌────────────────┐          
        │    analyst     │          
        └───────┬────────┘          
                │                    
                ▼                    
        ┌────────────────┐          
        │    critique    │          
        └───────┬────────┘          
                │                    
                ▼                    
        ┌────────────────┐          
        │  user_proxy    │          
        └───────┬────────┘          
                │                    
        ┌───────┴────────┐          
        │                │          
        ▼                ▼          
┌──────────────┐  ┌──────────────┐  
│  synthesis   │  │   __end__    │  
└──────────────┘  └──────────────┘  
```

---

## 📊 配置文件位置

- **模型配置**：`config/agent_llm_config.json`
- **Agent代码**：`src/agents/agent.py`
- **主入口**：`src/main.py`

---

## 🎯 快速测试

```bash
# 启动服务
python -m src.main

# 或者使用测试工具
curl -X POST http://localhost:5000/stream_run \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{
      "role": "user",
      "content": [{"type": "text", "text": "人工智能在教育领域的应用"}]
    }]
  }'
```

---

## 📝 总结

本系统通过 **LangGraph** 实现了多Agent协作，每个Agent都有明确的职责和配置：

1. **信息搜集Agent** - 负责数据收集和质量评估
2. **分析Agent** - 负责深度分析和趋势预测
3. **批判Agent** - 负责质量控制和质量把关
4. **用户代理人Agent** - 负责迭代控制和决策路由
5. **综合Agent** - 负责最终报告生成

通过反馈循环机制，系统能够自动识别问题并进行迭代改进，最终生成高质量的研究报告。

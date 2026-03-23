# 🏗️ 多Agent协作研究系统 - 技术架构文档

## 📑 目录

- [1. 项目概述](#1-项目概述)
- [2. 技术架构设计](#2-技术架构设计)
- [3. 实施逻辑](#3-实施逻辑)
- [4. 核心组件详解](#4-核心组件详解)
- [5. 数据流转机制](#5-数据流转机制)
- [6. 关键技术实现](#6-关键技术实现)
- [7. 部署架构](#7-部署架构)
- [8. 扩展性设计](#8-扩展性设计)

---

## 1. 项目概述

### 1.1 项目定位

**多Agent协作研究系统**是一个基于LangGraph框架构建的智能研究助手，模拟学术研究流程，通过多个专业Agent协作完成复杂问题的深度研究。

### 1.2 核心特性

```
✅ 多Agent协作 - 5个专业Agent分工协作
✅ 反馈循环机制 - 自动迭代优化研究结果
✅ 多源数据融合 - 联网搜索+多角度检索
✅ 质量控制体系 - 三档反馈机制
✅ 自动报告生成 - 结构化的研究报告
✅ 短期记忆支持 - 保持对话上下文
```

### 1.3 技术栈

| 层级 | 技术选型 | 版本 |
|------|---------|------|
| **框架层** | LangGraph | 1.0.2 |
| | LangChain | 1.0.3 |
| **模型层** | Doubao Seed | 2.0 Pro |
| **搜索服务** | SearchClient (coze-coding-dev-sdk) | 0.5.11 |
| **存储层** | PostgreSQL / Memory | - |
| **服务层** | FastAPI | 0.135.1 |
| | Uvicorn | 0.41.0 |

---

## 2. 技术架构设计

### 2.1 整体架构图

```
┌────────────────────────────────────────────────────────────────────┐
│                          客户端层 (Client Layer)                      │
│   Web UI  |  API Client  |  CLI  |  SDK Integration                │
└────────────────────────────────────────────────────────────────────┘
                                ↓ HTTPS/SSE
┌────────────────────────────────────────────────────────────────────┐
│                        API服务层 (API Layer)                          │
│  ┌─────────────┐  ┌──────────────┐  ┌────────────────┐           │
│  │ /stream_run │  │ /run         │  │ /v1/chat/...  │           │
│  │ 流式响应     │  │ 同步响应     │  │ OpenAI兼容    │           │
│  └─────────────┘  └──────────────┘  └────────────────┘           │
│                                                                      │
│  FastAPI + Uvicorn + StreamingResponse                              │
└────────────────────────────────────────────────────────────────────┘
                                ↓
┌────────────────────────────────────────────────────────────────────┐
│                    Agent协作层 (Agent Layer)                         │
│  ┌──────────────────────────────────────────────────────────────┐ │
│  │              LangGraph StateGraph 工作流引擎                   │ │
│  └──────────────────────────────────────────────────────────────┘ │
│                                                                      │
│  ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐      │
│  │Collector │ → │ Analyst  │ → │ Critic   │ → │UserProxy │      │
│  │信息搜集   │   │数据分析   │   │批判审查   │   │用户代理   │      │
│  └──────────┘   └──────────┘   └──────────┘   └──────────┘      │
│       ↑                                               ↓              │
│       └─────────────────────────────────────────────┘              │
│                        反馈循环 (Feedback Loop)                     │
│                                                                      │
│                              ↓                                      │
│                      ┌──────────┐                                  │
│                      │Synthesis │                                  │
│                      │报告综合   │                                  │
│                      └──────────┘                                  │
└────────────────────────────────────────────────────────────────────┘
                                ↓
┌────────────────────────────────────────────────────────────────────┐
│                    基础设施层 (Infrastructure Layer)                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐           │
│  │ LLM Service  │  │ Search API   │  │  Storage     │           │
│  │ Doubao Seed  │  │ SearchClient │  │ PostgreSQL   │           │
│  └──────────────┘  └──────────────┘  └──────────────┘           │
└────────────────────────────────────────────────────────────────────┘
```

### 2.2 分层职责

| 层级 | 职责 | 关键组件 |
|------|------|---------|
| **客户端层** | 用户交互、请求发起 | Web UI, CLI, SDK |
| **API服务层** | 请求处理、响应流式输出 | FastAPI, Uvicorn |
| **Agent协作层** | 多Agent协调、状态管理、工作流编排 | LangGraph StateGraph |
| **基础设施层** | 模型推理、数据检索、状态持久化 | LLM, Search, DB |

---

## 3. 实施逻辑

### 3.1 核心工作流程

```
用户输入研究主题
      ↓
[初始化状态] → 创建 ResearchState
      ↓
┌─────────────────────────────────────────────┐
│          第一轮迭代 (Iteration #1)            │
├─────────────────────────────────────────────┤
│ ① 信息搜集Agent                              │
│   - 多角度搜索（最新研究、数据、专家观点）     │
│   - 数据质量评估（1-10分）                    │
│   - 输出: collection_output                  │
│      ↓                                       │
│ ② 分析Agent                                  │
│   - 深度分析数据                             │
│   - 提取核心发现、趋势预测                    │
│   - 输出: analysis_output                    │
│      ↓                                       │
│ ③ 批判Agent                                  │
│   - 审查逻辑漏洞、数据偏差                    │
│   - 输出反馈类型和评分                       │
│   - 输出: critique_output                    │
│      ↓                                       │
│ ④ 用户代理人Agent                            │
│   - 判断是否需要迭代                         │
│   - 决策: continue / synthesize / end        │
└─────────────────────────────────────────────┘
      ↓
  [条件判断]
      ├─ score >= 7 → 进入综合阶段
      ├─ score < 7 && iteration < max → 继续迭代
      └─ iteration >= max → 强制综合
      ↓
┌─────────────────────────────────────────────┐
│          第二/三轮迭代 (可选)                 │
│  根据反馈类型路由到对应Agent改进              │
│  - target_agent = "collector" → 补充数据     │
│  - target_agent = "analyst" → 改进分析       │
└─────────────────────────────────────────────┘
      ↓
⑤ 综合Agent
   - 整合所有信息
   - 生成结构化报告
   - 输出: final_report
      ↓
[完成] → 返回最终研究报告
```

### 3.2 状态流转逻辑

```python
# 初始化状态
ResearchState = {
    "research_topic": "人工智能在医疗领域的应用",
    "iteration_count": 1,
    "max_iterations": 3,
    "feedback_history": [],
    "decision_history": [],
    "status": "ongoing"
}

# 第一次搜集后
ResearchState = {
    ...,
    "collection_output": {
        "agent_name": "information_collector",
        "output": "收集到的数据...",
        "confidence": 0.75
    }
}

# 第一次批判后
ResearchState = {
    ...,
    "feedback_history": [{
        "agent": "critique",
        "type": "critical_issue",  # 关键问题
        "score": 6,                # 低于7分
        "target_agent": "collector" # 需要补充数据
    }]
}

# 决策：继续迭代
→ 返回信息搜集Agent补充数据

# 第二次批判后
ResearchState = {
    ...,
    "feedback_history": [{
        "agent": "critique",
        "type": "optimization_suggestion",
        "score": 8,  # 达标
        "target_agent": "none"
    }]
}

# 决策：进入综合
→ 综合Agent生成最终报告
```

---

## 4. 核心组件详解

### 4.1 Agent节点设计

#### 4.1.1 信息搜集Agent (Information Collector)

**核心职责**：多源数据检索与质量评估

**技术实现**：
```python
def information_collector_agent(state: ResearchState) -> dict:
    """
    使用 SearchClient 进行多角度搜索
    """
    # 1. 构建搜索查询
    search_queries = [
        f"{topic} 最新研究",
        f"{topic} 数据统计",
        f"{topic} 专家观点",
        f"{topic} 案例"
    ]
    
    # 2. 调用搜索服务
    ctx = new_context(method="research.search")
    search_client = SearchClient(ctx=ctx)
    
    for query in search_queries:
        response = search_client.web_search_with_summary(
            query=query,
            count=3
        )
        # 收集数据...
    
    # 3. LLM评估数据质量
    quality_result = llm.invoke(quality_check_prompt)
    
    # 4. 返回状态更新
    return {
        "collection_output": output,
        "confidence": confidence
    }
```

**关键特性**：
- 多角度搜索策略（研究、数据、观点、案例）
- 数据质量自动评估（1-10分）
- 来源可信度验证
- 反馈历史感知（补充缺失数据）

---

#### 4.1.2 分析Agent (Analyst)

**核心职责**：深度分析与趋势预测

**技术实现**：
```python
def analysis_agent(state: ResearchState) -> dict:
    """
    使用高级模型进行深度分析
    """
    llm = ChatOpenAI(
        model="doubao-seed-2-0-pro-260215",
        temperature=0.3  # 低温度保证分析稳定性
    )
    
    # 分析框架
    analysis_prompt = f"""
    请基于数据提供：
    1. 核心发现（3-5个）
    2. 趋势预测
    3. 关键洞察
    4. 数据支撑
    5. 置信度评估
    """
    
    return {
        "analysis_output": analysis_result,
        "confidence": confidence
    }
```

**关键特性**：
- 使用Pro版模型（更强大的推理能力）
- 结构化分析输出
- 置信度自评估
- 反馈改进机制

---

#### 4.1.3 批判Agent (Critic)

**核心职责**：质量控制与问题识别

**技术实现**：
```python
def critique_agent(state: ResearchState) -> dict:
    """
    批判性审查分析结果
    """
    # 三档反馈机制
    feedback_types = {
        "fatal_error": "致命错误，立即终止",
        "critical_issue": "关键问题，触发迭代",
        "optimization_suggestion": "优化建议，记录但不阻塞"
    }
    
    # 审查维度
    critique_prompt = f"""
    请从以下维度审查：
    1. 逻辑漏洞
    2. 数据偏差
    3. 因果关系
    4. 忽视因素
    
    输出JSON：
    {{
      "feedback_type": "<类型>",
      "score": <1-10>,
      "target_agent": "collector/analyst/none"
    }}
    """
    
    return {
        "feedback_history": feedback_history + [feedback]
    }
```

**评分规则**：
| 分数区间 | 含义 | 后续动作 |
|---------|------|---------|
| 9-10分 | 优秀 | 直接综合 |
| 7-8分 | 合格 | 进入综合 |
| 4-6分 | 需改进 | 继续迭代 |
| 1-3分 | 严重问题 | 重新分析 |

---

#### 4.1.4 用户代理人Agent (User Proxy)

**核心职责**：迭代控制与决策路由

**技术实现**：
```python
def should_continue(state: ResearchState) -> Literal["continue", "synthesize", "end"]:
    """
    条件路由决策
    """
    latest_feedback = state["feedback_history"][-1]
    
    # 规则1: 达到最大迭代次数
    if state["iteration_count"] >= state["max_iterations"]:
        return "synthesize"
    
    # 规则2: 致命错误
    if latest_feedback["type"] == "fatal_error":
        if state["iteration_count"] < state["max_iterations"]:
            return "continue"
        else:
            return "synthesize"
    
    # 规则3: 评分达标
    if latest_feedback["score"] >= 7:
        return "synthesize"
    
    # 规则4: 关键问题
    if latest_feedback["type"] == "critical_issue":
        state["iteration_count"] += 1
        return "continue"
    
    return "synthesize"
```

**路由逻辑**：
```
user_proxy → [条件判断]
              ├─ continue → collector/analyst
              ├─ synthesize → synthesis
              └─ end → END
```

---

#### 4.1.5 综合Agent (Synthesis)

**核心职责**：最终报告生成

**报告结构**：
```markdown
# 研究报告：{主题}

## 执行摘要
（200字核心结论）

## 一、研究背景与目的

## 二、数据来源与方法

## 三、核心发现
### 3.1 主要发现
### 3.2 趋势预测
### 3.3 关键洞察

## 四、局限性说明

## 五、建议与展望

## 六、参考文献
```

---

### 4.2 状态管理 (ResearchState)

**数据结构**：
```python
class ResearchState(TypedDict):
    # 输入
    messages: List[Dict[str, Any]]      # 用户消息
    research_topic: str                 # 研究主题
    user_feedback: Optional[str]        # 用户反馈
    
    # Agent输出
    collection_output: Optional[AgentOutput]
    analysis_output: Optional[AgentOutput]
    critique_output: Optional[AgentOutput]
    synthesis_output: Optional[AgentOutput]
    
    # 控制
    feedback_history: List[FeedbackItem]
    iteration_count: int
    max_iterations: int
    decision_history: List[str]
    
    # 输出
    final_report: Optional[str]
    status: Literal["ongoing", "completed", "failed"]
```

**状态持久化**：
```python
# 优先使用PostgreSQL持久化
checkpointer = get_memory_saver()  # AsyncPostgresSaver

# 降级为内存存储
checkpointer = MemorySaver()
```

---

## 5. 数据流转机制

### 5.1 消息流转

```
用户输入 → HTTP Request
    ↓
FastAPI接收 → 解析JSON Body
    ↓
GraphService → 创建 Context
    ↓
LangGraph → StateGraph.invoke()
    ↓
Agent节点 → 读取State → 处理 → 返回更新
    ↓
StateGraph → 聚合状态更新
    ↓
循环/终止决策
    ↓
最终状态 → HTTP Response (SSE流式)
```

### 5.2 SSE流式输出

```python
async def stream_sse():
    async for chunk in graph.astream(payload):
        # 格式化为SSE事件
        yield f"data: {json.dumps(chunk)}\n\n"

# 客户端接收
event: message
data: {"agent": "collector", "output": "..."}

event: message
data: {"agent": "analyst", "output": "..."}
```

### 5.3 Checkpoint机制

```python
# 每个session有独立的checkpointer
config = {
    "configurable": {
        "thread_id": session_id  # 会话ID
    }
}

# 状态持久化
checkpointer.put(
    config,
    checkpoint={
        "state": current_state,
        "metadata": {...}
    }
)

# 恢复状态
checkpoint = checkpointer.get(config)
```

---

## 6. 关键技术实现

### 6.1 LangGraph工作流编排

**核心代码**：
```python
def build_agent():
    # 创建状态图
    workflow = StateGraph(ResearchState)
    
    # 添加节点
    workflow.add_node("collector", information_collector_agent)
    workflow.add_node("analyst", analysis_agent)
    workflow.add_node("critique", critique_agent)
    workflow.add_node("user_proxy", user_agent)
    workflow.add_node("synthesis", synthesis_agent)
    
    # 设置入口
    workflow.set_entry_point("collector")
    
    # 添加边（顺序流程）
    workflow.add_edge("collector", "analyst")
    workflow.add_edge("analyst", "critique")
    workflow.add_edge("critique", "user_proxy")
    
    # 添加条件边（分支流程）
    workflow.add_conditional_edges(
        "user_proxy",
        should_continue,
        {
            "continue": "collector",  # 反馈循环
            "synthesize": "synthesis", # 进入综合
            "end": END                 # 结束
        }
    )
    
    # 综合后结束
    workflow.add_edge("synthesis", END)
    
    # 编译图
    return workflow.compile(checkpointer=MemorySaver())
```

**关键概念**：
- **StateGraph**: 状态图，管理Agent节点和状态流转
- **Node**: Agent处理函数，接收状态返回更新
- **Edge**: 节点间的连接关系
- **Conditional Edge**: 条件分支路由
- **Checkpointer**: 状态持久化机制

---

### 6.2 多模态消息处理

**输入格式兼容**：
```python
# 支持多种消息格式
message = {
    "role": "user",
    "content": [
        {
            "type": "text",
            "content": {"text": "研究主题"}
        }
    ]
}

# 提取逻辑
def extract_text_from_message(message):
    content = message.get("content", [])
    if isinstance(content, list):
        for part in content:
            if part.get("type") == "text":
                return part.get("content", {}).get("text", "")
    return str(content)
```

---

### 6.3 错误处理与降级

**三层降级机制**：
```python
# 1. LLM调用失败 → 重试
for attempt in range(3):
    try:
        response = llm.invoke(prompt)
        break
    except Exception as e:
        if attempt == 2:
            return fallback_response()

# 2. 搜索服务失败 → 跳过该搜索
try:
    search_response = search_client.web_search(query)
except Exception as e:
    logger.warning(f"Search failed: {e}")
    # 继续处理其他搜索结果

# 3. 数据库连接失败 → 退化为内存存储
def get_memory_saver():
    try:
        return AsyncPostgresSaver(pool)
    except:
        return MemorySaver()  # 降级方案
```

---

### 6.4 性能优化

**并发优化**：
```python
# 1. 异步I/O
async def astream():
    async for chunk in graph.astream():
        yield chunk

# 2. 连接池
pool = AsyncConnectionPool(
    conninfo=db_url,
    min_size=1,
    max_size=10,
    max_idle=300
)

# 3. 流式输出（减少首字延迟）
return StreamingResponse(
    stream_generator(),
    media_type="text/event-stream"
)
```

**超时控制**：
```python
# 全局超时
TIMEOUT_SECONDS = 900  # 15分钟

# LLM调用超时
llm = ChatOpenAI(
    timeout=600  # 10分钟
)

# 数据库连接超时
DB_CONNECTION_TIMEOUT = 15
```

---

## 7. 部署架构

### 7.1 单机部署架构

```
┌─────────────────────────────────────────┐
│           单机服务器                      │
│  ┌───────────────────────────────────┐  │
│  │   FastAPI + Uvicorn (Port 5000)   │  │
│  └───────────────────────────────────┘  │
│                  ↓                       │
│  ┌───────────────────────────────────┐  │
│  │   LangGraph Agent Process         │  │
│  └───────────────────────────────────┘  │
│          ↓            ↓                 │
│  ┌─────────────┐  ┌─────────────┐      │
│  │ PostgreSQL  │  │ Memory      │      │
│  │ (持久化)    │  │ (缓存)      │      │
│  └─────────────┘  └─────────────┘      │
└─────────────────────────────────────────┘
          ↓                  ↓
   ┌─────────────┐    ┌─────────────┐
   │ Doubao API  │    │ Search API  │
   │ (模型服务)  │    │ (搜索服务)  │
   └─────────────┘    └─────────────┘
```

### 7.2 生产环境架构

```
┌────────────────────────────────────────────────────────┐
│                    负载均衡 (Nginx/ALB)                 │
└────────────────────────────────────────────────────────┘
                         ↓
    ┌────────────────────┼────────────────────┐
    ↓                    ↓                    ↓
┌─────────┐         ┌─────────┐         ┌─────────┐
│ Pod #1  │         │ Pod #2  │         │ Pod #3  │
│ FastAPI │         │ FastAPI │         │ FastAPI │
└─────────┘         └─────────┘         └─────────┘
    ↓                    ↓                    ↓
┌─────────────────────────────────────────────────────┐
│               PostgreSQL Cluster                     │
│         (Primary + Read Replicas)                    │
└─────────────────────────────────────────────────────┘
                         ↓
         ┌───────────────┼───────────────┐
         ↓               ↓               ↓
    ┌─────────┐    ┌─────────┐    ┌─────────┐
    │ Doubao  │    │ Search  │    │ Monitor │
    │ Model   │    │ Service │    │ Service │
    └─────────┘    └─────────┘    └─────────┘
```

---

## 8. 扩展性设计

### 8.1 新增Agent

```python
# 1. 定义新Agent
def new_agent(state: ResearchState) -> dict:
    """新增Agent的处理逻辑"""
    # 处理逻辑
    return {"new_output": result}

# 2. 添加到工作流
workflow.add_node("new_agent", new_agent)

# 3. 调整流程
workflow.add_edge("analyst", "new_agent")
workflow.add_edge("new_agent", "critique")
```

### 8.2 扩展反馈类型

```python
# 新增反馈类型
feedback_types = {
    "fatal_error": {...},
    "critical_issue": {...},
    "optimization_suggestion": {...},
    "user_intervention": "需要用户介入决策",  # 新增
    "domain_expert": "需要领域专家审核"       # 新增
}
```

### 8.3 接入新的数据源

```python
# 新增数据源接口
class DataSource(ABC):
    @abstractmethod
    def search(self, query: str) -> List[Data]:
        pass

# 实现新数据源
class ArxivSource(DataSource):
    def search(self, query: str) -> List[Data]:
        # 搜索ArXiv论文
        return papers

# 在搜集Agent中集成
sources = [
    WebSearchSource(),
    ArxivSource(),  # 新增
    DatabaseSource()  # 新增
]
```

### 8.4 多语言支持

```python
# 国际化配置
SUPPORTED_LANGUAGES = ["zh-CN", "en-US", "ja-JP"]

def get_prompt_template(lang: str) -> str:
    templates = {
        "zh-CN": "请分析以下数据...",
        "en-US": "Please analyze the following data...",
        "ja-JP": "以下のデータを分析してください..."
    }
    return templates.get(lang, templates["zh-CN"])
```

---

## 9. 技术亮点总结

### 9.1 架构亮点

| 亮点 | 说明 |
|------|------|
| **工作流引擎** | 基于LangGraph的状态图，支持复杂的反馈循环 |
| **多Agent协作** | 5个专业Agent分工明确，协作高效 |
| **质量控制** | 三档反馈机制，自动迭代优化 |
| **状态管理** | 支持持久化和内存模式，灵活降级 |
| **流式输出** | SSE实时推送，提升用户体验 |

### 9.2 技术创新

```
✅ 反馈循环机制 - 自动识别问题并迭代改进
✅ 条件路由决策 - 基于评分动态调整流程
✅ 多角度搜索 - 确保数据全面性
✅ 结构化输出 - 标准化的研究报告格式
✅ 错误降级 - 多层保障确保系统可用性
```

---

## 10. 参考文档

- [LangGraph官方文档](https://langchain-ai.github.io/langgraph/)
- [LangChain官方文档](https://python.langchain.com/)
- [FastAPI官方文档](https://fastapi.tiangolo.com/)
- [项目仓库](https://github.com/duyerei/ResearchAgent)

---

**文档版本**: v1.0
**最后更新**: 2024年
**维护者**: duyerei

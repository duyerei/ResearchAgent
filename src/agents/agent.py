"""
复杂问题研究系统 - 多Agent协作架构
实现信息搜集、分析、批判、综合四大Agent的协作与反馈循环
"""

import os
import json
from typing import TypedDict, List, Optional, Literal, Annotated, Any, Dict
from datetime import datetime
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage, HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
from coze_coding_dev_sdk import SearchClient
from coze_coding_utils.runtime_ctx.context import new_context, default_headers

# ============================================================================
# 状态定义
# ============================================================================

class FeedbackItem(TypedDict):
    """反馈项"""
    agent: str  # 来自哪个Agent
    type: Literal["fatal_error", "critical_issue", "optimization_suggestion"]  # 反馈类型
    score: int  # 1-10分
    content: str  # 反馈内容
    target_agent: str  # 目标Agent
    timestamp: str  # 时间戳


class AgentOutput(TypedDict):
    """Agent输出"""
    agent_name: str
    output: str
    confidence: float
    iteration: int
    timestamp: str


class ResearchState(TypedDict):
    """研究系统状态"""
    # 标准输入字段（兼容框架）
    messages: List[Dict[str, Any]]  # 消息列表
    
    # 用户输入
    research_topic: str  # 研究主题
    user_feedback: Optional[str]  # 用户反馈
    
    # 各Agent输出
    collection_output: Optional[AgentOutput]  # 信息搜集Agent输出
    analysis_output: Optional[AgentOutput]  # 分析Agent输出
    critique_output: Optional[AgentOutput]  # 批判Agent输出
    synthesis_output: Optional[AgentOutput]  # 综合Agent输出
    
    # 反馈历史
    feedback_history: List[FeedbackItem]  # 反馈历史
    
    # 迭代控制
    iteration_count: int  # 当前迭代次数
    max_iterations: int  # 最大迭代次数
    
    # 决策历史
    decision_history: List[str]  # 决策历史记录
    
    # 最终结果
    final_report: Optional[str]  # 最终报告
    status: Literal["ongoing", "completed", "failed"]  # 状态


# ============================================================================
# LLM客户端初始化
# ============================================================================

def get_llm_client(model: str = "doubao-seed-1-8-251228", temperature: float = 0.7):
    """获取LLM客户端"""
    api_key = os.getenv("COZE_WORKLOAD_IDENTITY_API_KEY")
    base_url = os.getenv("COZE_INTEGRATION_MODEL_BASE_URL")
    
    return ChatOpenAI(
        model=model,
        api_key=api_key,
        base_url=base_url,
        temperature=temperature,
        streaming=True,
        timeout=600,
        default_headers=default_headers(None) if os.getenv("COZE_WORKLOAD_IDENTITY_API_KEY") else {}
    )


# ============================================================================
# Agent节点实现
# ============================================================================

def information_collector_agent(state: ResearchState) -> dict:
    """
    信息搜集Agent
    职责：多源检索相关文献、数据
    """
    print(f"\n{'='*60}")
    print(f"🔍 信息搜集Agent - 迭代 #{state.get('iteration_count', 1)}")
    print(f"{'='*60}")
    
    # 从 messages 中提取研究主题
    messages = state.get("messages", [])
    if messages and len(messages) > 0:
        # 提取用户消息内容
        first_msg = messages[0]
        content = first_msg.get("content", [])
        
        # 如果 content 是列表，提取文本
        if isinstance(content, list):
            text_parts = []
            for part in content:
                if isinstance(part, dict) and part.get("type") == "text":
                    text_parts.append(part.get("text", ""))
                elif isinstance(part, str):
                    text_parts.append(part)
            topic = " ".join(text_parts).strip()
        else:
            topic = str(content).strip()
    else:
        topic = state.get("research_topic", "未知主题")
    
    # 如果状态中没有 research_topic，初始化它
    if not state.get("research_topic"):
        state = {**state, "research_topic": topic}
    
    topic = state["research_topic"]
    feedback = state.get("user_feedback", "")
    previous_feedbacks = [f for f in state.get("feedback_history", []) if f["target_agent"] == "collector"]
    
    # 如果有之前的反馈，需要补充数据
    supplement_context = ""
    if previous_feedbacks:
        supplement_context = "\n\n之前的反馈需要改进：\n"
        for fb in previous_feedbacks[-2:]:  # 只看最近2条
            supplement_context += f"- [{fb['agent']}]: {fb['content']}\n"
    
    # 使用搜索工具收集信息
    ctx = new_context(method="research.search")
    search_client = SearchClient(ctx=ctx)
    
    # 多角度搜索
    search_queries = [
        f"{topic} 最新研究",
        f"{topic} 数据统计",
        f"{topic} 专家观点",
        f"{topic} 案例"
    ]
    
    collected_data = []
    sources = []
    
    for query in search_queries:
        try:
            response = search_client.web_search_with_summary(query=query, count=3)
            if response.web_items:
                for item in response.web_items:
                    collected_data.append({
                        "title": item.title,
                        "snippet": item.snippet,
                        "url": item.url,
                        "source": item.site_name
                    })
                    sources.append(item.url)
        except Exception as e:
            print(f"搜索失败 ({query}): {e}")
    
    # 整理搜集结果
    data_summary = f"研究主题: {topic}\n\n"
    data_summary += "## 收集到的数据来源:\n\n"
    
    for i, data in enumerate(collected_data[:10], 1):  # 限制为前10条
        data_summary += f"### 来源 {i}: {data['title']}\n"
        data_summary += f"- 来源网站: {data['source']}\n"
        data_summary += f"- 摘要: {data['snippet']}\n"
        data_summary += f"- URL: {data['url']}\n\n"
    
    if feedback:
        data_summary += f"\n## 用户补充信息:\n{feedback}\n"
    
    # 使用LLM评估数据质量
    llm = get_llm_client(temperature=0.3)
    
    quality_check_prompt = f"""你是一个数据质量评估专家。请评估以下收集到的数据质量。

{data_summary}

请以JSON格式输出评估结果:
{{
  "quality_score": <1-10分>,
  "data_completeness": "<数据完整性评价>",
  "source_credibility": "<来源可信度评价>",
  "missing_aspects": ["<缺失的方面1>", "<缺失的方面2>"],
  "supplement_recommendations": ["<补充建议1>", "<补充建议2>"]
}}

只输出JSON，不要其他文字。"""
    
    try:
        response = llm.invoke([HumanMessage(content=quality_check_prompt)])
        quality_result = json.loads(response.content)
        confidence = quality_result.get("quality_score", 7) / 10.0
    except:
        confidence = 0.7
        quality_result = {"quality_score": 7}
    
    output = AgentOutput(
        agent_name="information_collector",
        output=data_summary,
        confidence=confidence,
        iteration=state.get("iteration_count", 1),
        timestamp=datetime.now().isoformat()
    )
    
    print(f"✅ 数据收集完成 - 质量评分: {quality_result.get('quality_score', 7)}/10")
    print(f"   收集了 {len(collected_data)} 条数据")
    
    iteration_count = state.get("iteration_count", 1)
    decision = f"迭代#{iteration_count} - 信息搜集Agent完成数据收集，置信度{confidence:.2f}"
    
    # 返回更新的状态
    updates = {
        "collection_output": output,
        "decision_history": state.get("decision_history", []) + [decision],
        "research_topic": topic,  # 确保保存主题
        "iteration_count": iteration_count,
        "max_iterations": state.get("max_iterations", 3),
        "feedback_history": state.get("feedback_history", []),
        "status": "ongoing"
    }
    
    return updates


def analysis_agent(state: ResearchState) -> dict:
    """
    分析Agent
    职责：对数据进行深度分析、趋势预测
    """
    print(f"\n{'='*60}")
    print(f"📊 分析Agent - 迭代 #{state.get('iteration_count', 1)}")
    print(f"{'='*60}")
    
    collection_output = state.get("collection_output")
    if not collection_output:
        return {
            "decision_history": state.get("decision_history", []) + ["分析失败：无数据输入"],
            "iteration_count": state.get("iteration_count", 1),
            "max_iterations": state.get("max_iterations", 3),
            "feedback_history": state.get("feedback_history", [])
        }
    
    data = collection_output["output"]
    topic = state.get("research_topic", "未知主题")
    previous_feedbacks = [f for f in state.get("feedback_history", []) if f.get("target_agent") == "analyst"]
    
    # 如果有之前的反馈，需要改进分析
    improve_context = ""
    if previous_feedbacks:
        improve_context = "\n\n之前的分析存在问题需要改进：\n"
        for fb in previous_feedbacks[-2:]:
            improve_context += f"- [{fb['agent']}]: {fb['content']}\n"
    
    # 使用LLM进行深度分析
    llm = get_llm_client(model="doubao-seed-2-0-pro-260215", temperature=0.3)
    
    analysis_prompt = f"""你是一个资深的研究分析师。请基于收集到的数据进行深度分析。

## 研究主题
{topic}

## 收集到的数据
{data}

{improve_context}

请提供以下分析内容：

### 1. 核心发现
（列出最重要的3-5个发现）

### 2. 趋势预测
（基于数据预测未来发展趋势）

### 3. 关键洞察
（深入分析背后的原因和逻辑）

### 4. 数据支撑
（每个结论都要引用具体数据）

### 5. 置信度评估
请给出本次分析的置信度（0-1之间的数值），并说明理由。

请以结构化的方式输出分析报告。"""
    
    response = llm.invoke([HumanMessage(content=analysis_prompt)])
    analysis_result = response.content
    
    # 提取置信度
    confidence = 0.8
    if isinstance(analysis_result, str) and "置信度" in analysis_result:
        try:
            import re
            match = re.search(r'置信度[：:]\s*([\d.]+)', analysis_result)
            if match:
                confidence = float(match.group(1))
        except:
            pass
    
    output = AgentOutput(
        agent_name="analyst",
        output=analysis_result if isinstance(analysis_result, str) else str(analysis_result),
        confidence=confidence,
        iteration=state.get("iteration_count", 1),
        timestamp=datetime.now().isoformat()
    )
    
    print(f"✅ 分析完成 - 置信度: {confidence:.2f}")
    
    iteration_count = state.get("iteration_count", 1)
    decision = f"迭代#{iteration_count} - 分析Agent完成数据分析，置信度{confidence:.2f}"
    
    return {
        "analysis_output": output,
        "decision_history": state.get("decision_history", []) + [decision],
        "iteration_count": iteration_count,
        "max_iterations": state.get("max_iterations", 3),
        "feedback_history": state.get("feedback_history", []),
        "research_topic": state.get("research_topic", ""),
        "collection_output": collection_output
    }


def critique_agent(state: ResearchState) -> dict:
    """
    批判Agent
    职责：找出分析中的逻辑漏洞、数据偏差
    """
    print(f"\n{'='*60}")
    print(f"🔎 批判Agent - 迭代 #{state.get('iteration_count', 1)}")
    print(f"{'='*60}")
    
    collection_output = state.get("collection_output")
    analysis_output = state.get("analysis_output")
    
    if not collection_output or not analysis_output:
        return {
            "decision_history": state.get("decision_history", []) + ["批判失败：缺少分析结果"],
            "iteration_count": state.get("iteration_count", 1),
            "max_iterations": state.get("max_iterations", 3),
            "feedback_history": state.get("feedback_history", [])
        }
    
    # 使用LLM进行批判性审查
    llm = get_llm_client(model="doubao-seed-2-0-pro-260215", temperature=0.5)
    
    critique_prompt = f"""你是一个严谨的研究批判专家。请对以下分析结果进行批判性审查。

## 原始数据
{collection_output['output']}

## 分析结果
{analysis_output['output']}

请从以下维度进行批判性审查：

### 1. 逻辑漏洞
（检查推理链条是否完整，有无逻辑跳跃）

### 2. 数据偏差
（检查样本是否充足，是否存在选择性偏差）

### 3. 因果关系
（检查相关性是否被误认为因果性）

### 4. 忽视因素
（是否有重要因素被忽略）

### 5. 改进建议
（具体指出需要改进的地方）

### 6. 反馈类型和评分
请输出：
- feedback_type: "fatal_error"（致命错误） / "critical_issue"（关键问题） / "optimization_suggestion"（优化建议）
- score: 1-10分（10分为完美，1分为严重问题）
- target_agent: "collector"（需要搜集Agent补充数据） / "analyst"（需要分析Agent改进） / "none"（无需返工）

请以JSON格式输出最终的批判结论：
{{
  "feedback_type": "<类型>",
  "score": <分数>,
  "target_agent": "<目标Agent>",
  "critical_issues": ["<关键问题1>", "<关键问题2>"],
  "recommendations": ["<建议1>", "<建议2>"]
}}"""
    
    response = llm.invoke([HumanMessage(content=critique_prompt)])
    critique_result = response.content
    
    # 解析批判结果
    feedback_type = "optimization_suggestion"
    score = 8
    target_agent = "none"
    
    try:
        # 尝试提取JSON部分
        import re
        critique_str = critique_result if isinstance(critique_result, str) else str(critique_result)
        json_match = re.search(r'\{[\s\S]*\}', critique_str)
        if json_match:
            critique_json = json.loads(json_match.group())
            feedback_type = critique_json.get("feedback_type", "optimization_suggestion")
            score = critique_json.get("score", 8)
            target_agent = critique_json.get("target_agent", "none")
    except:
        pass
    
    # 创建反馈项
    feedback = FeedbackItem(
        agent="critique",
        type=feedback_type,
        score=score,
        content=critique_result if isinstance(critique_result, str) else str(critique_result),
        target_agent=target_agent,
        timestamp=datetime.now().isoformat()
    )
    
    output = AgentOutput(
        agent_name="critique",
        output=critique_result if isinstance(critique_result, str) else str(critique_result),
        confidence=score / 10.0,
        iteration=state.get("iteration_count", 1),
        timestamp=datetime.now().isoformat()
    )
    
    print(f"✅ 批判完成 - 评分: {score}/10")
    print(f"   反馈类型: {feedback_type}")
    print(f"   目标Agent: {target_agent}")
    
    iteration_count = state.get("iteration_count", 1)
    decision = f"迭代#{iteration_count} - 批判Agent完成审查，评分{score}/10，类型{feedback_type}"
    
    return {
        "critique_output": output,
        "feedback_history": state.get("feedback_history", []) + [feedback],
        "decision_history": state.get("decision_history", []) + [decision],
        "iteration_count": iteration_count,
        "max_iterations": state.get("max_iterations", 3),
        "research_topic": state.get("research_topic", ""),
        "collection_output": collection_output,
        "analysis_output": analysis_output
    }


def user_agent(state: ResearchState) -> dict:
    """
    用户代理人Agent
    职责：根据用户反馈调整研究方向
    """
    print(f"\n{'='*60}")
    print(f"👤 用户代理人Agent - 迭代 #{state.get('iteration_count', 1)}")
    print(f"{'='*60}")
    
    # 检查是否需要用户反馈
    critique_output = state.get("critique_output")
    user_feedback = state.get("user_feedback")
    
    # 如果是第一次或者有用户反馈，则记录
    if user_feedback:
        print(f"📝 收到用户反馈: {user_feedback[:100]}...")
        iteration_count = state.get("iteration_count", 1)
        decision = f"迭代#{iteration_count} - 用户代理人接收用户反馈，调整研究方向"
        return {
            "decision_history": state.get("decision_history", []) + [decision],
            "iteration_count": iteration_count,
            "max_iterations": state.get("max_iterations", 3),
            "feedback_history": state.get("feedback_history", [])
        }
    
    # 否则，检查是否需要人工介入
    if critique_output:
        llm = get_llm_client(temperature=0.3)
        
        feedback_history = state.get("feedback_history", [])
        
        intervention_prompt = f"""你是一个用户代理助手。请判断当前研究是否需要人工介入。

## 当前迭代次数
{state.get('iteration_count', 1)} / {state.get('max_iterations', 3)}

## 批判结果
{critique_output['output']}

## 反馈历史
{json.dumps(feedback_history[-3:] if feedback_history else [], ensure_ascii=False, indent=2)}

请判断：
1. 是否已经达到最大迭代次数？
2. 是否存在致命错误需要人工介入？
3. 研究结果是否已经足够完善？

请以JSON格式输出：
{{
  "need_intervention": true/false,
  "reason": "<理由>",
  "action": "<建议操作>"
}}"""
        
        response = llm.invoke([HumanMessage(content=intervention_prompt)])
        
        try:
            import re
            response_str = response.content if isinstance(response.content, str) else str(response.content)
            json_match = re.search(r'\{[\s\S]*\}', response_str)
            if json_match:
                result = json.loads(json_match.group())
                if result.get("need_intervention", False):
                    print(f"⚠️  需要人工介入: {result.get('reason', '未知原因')}")
        except:
            pass
    
    iteration_count = state.get("iteration_count", 1)
    decision = f"迭代#{iteration_count} - 用户代理人检查完成"
    
    return {
        "decision_history": state.get("decision_history", []) + [decision],
        "iteration_count": iteration_count,
        "max_iterations": state.get("max_iterations", 3),
        "feedback_history": state.get("feedback_history", []),
        "critique_output": critique_output,
        "research_topic": state.get("research_topic", "")
    }


def synthesis_agent(state: ResearchState) -> dict:
    """
    综合Agent
    职责：整合多方观点，生成最终报告
    """
    print(f"\n{'='*60}")
    print(f"📑 综合Agent - 迭代 #{state.get('iteration_count', 1)}")
    print(f"{'='*60}")
    
    collection_output = state.get("collection_output")
    analysis_output = state.get("analysis_output")
    critique_output = state.get("critique_output")
    
    if not collection_output or not analysis_output:
        return {
            "decision_history": state.get("decision_history", []) + ["综合失败：缺少必要输入"],
            "iteration_count": state.get("iteration_count", 1),
            "max_iterations": state.get("max_iterations", 3),
            "feedback_history": state.get("feedback_history", []),
            "status": "failed"
        }
    
    # 使用LLM综合所有信息
    llm = get_llm_client(model="doubao-seed-2-0-pro-260215", temperature=0.3)
    
    critique_content = critique_output['output'] if critique_output else '无批判性意见'
    
    synthesis_prompt = f"""你是一个资深的研究报告撰写专家。请基于以下信息生成最终研究报告。

## 研究主题
{state.get('research_topic', '未知主题')}

## 数据搜集结果
{collection_output['output']}

## 分析结果
{analysis_output['output']}

## 批判性意见
{critique_content}

## 迭代历史
当前第 {state.get('iteration_count', 1)} 轮迭代，共经历 {len(state.get('feedback_history', []))} 次反馈修正。

请生成一份结构完整的最终研究报告，包含：

# 研究报告：{state.get('research_topic', '未知主题')}

## 执行摘要
（200字以内的核心结论）

## 一、研究背景与目的

## 二、数据来源与方法
（说明数据来源、样本规模、分析方法）

## 三、核心发现
### 3.1 主要发现
### 3.2 趋势预测
### 3.3 关键洞察

## 四、局限性说明
（诚实地说明研究的局限性和偏差）

## 五、建议与展望

## 六、参考文献
（列出所有数据来源）

请确保报告客观、准确、结构清晰。"""
    
    response = llm.invoke([HumanMessage(content=synthesis_prompt)])
    final_report = response.content if isinstance(response.content, str) else str(response.content)
    
    output = AgentOutput(
        agent_name="synthesis",
        output=final_report,
        confidence=0.9,
        iteration=state.get("iteration_count", 1),
        timestamp=datetime.now().isoformat()
    )
    
    print(f"✅ 报告生成完成")
    
    iteration_count = state.get("iteration_count", 1)
    decision = f"迭代#{iteration_count} - 综合Agent生成最终报告"
    
    # 返回最终状态，包含消息格式
    return {
        "synthesis_output": output,
        "final_report": final_report,
        "status": "completed",
        "decision_history": state.get("decision_history", []) + [decision],
        "iteration_count": iteration_count,
        "max_iterations": state.get("max_iterations", 3),
        "feedback_history": state.get("feedback_history", []),
        "messages": state.get("messages", []) + [{"role": "assistant", "content": final_report}]
    }


# ============================================================================
# 路由逻辑
# ============================================================================

def should_continue(state: ResearchState) -> Literal["continue", "synthesize", "end"]:
    """
    判断是否需要继续迭代
    - 如果评分低于7分且未达到最大迭代次数，继续迭代
    - 如果评分>=7分或达到最大迭代次数，进入综合阶段
    """
    critique_output = state.get("critique_output")
    
    if not critique_output:
        return "synthesize"
    
    # 获取最新的反馈
    feedback_history = state.get("feedback_history", [])
    latest_feedback = feedback_history[-1] if feedback_history else None
    
    if not latest_feedback:
        return "synthesize"
    
    # 检查是否达到最大迭代次数
    iteration_count = state.get("iteration_count", 1)
    max_iterations = state.get("max_iterations", 3)
    
    if iteration_count >= max_iterations:
        print(f"\n⚠️  达到最大迭代次数 {max_iterations}，强制结束迭代")
        return "synthesize"
    
    # 检查反馈类型
    feedback_type = latest_feedback.get("type", "optimization_suggestion")
    score = latest_feedback.get("score", 8)
    target_agent = latest_feedback.get("target_agent", "none")
    
    # 致命错误：立即终止并返工
    if feedback_type == "fatal_error":
        print(f"\n🔴 发现致命错误，需要返工")
        if iteration_count < max_iterations:
            return "continue"
        else:
            return "synthesize"
    
    # 评分>=7分：直接进入综合
    if score >= 7:
        print(f"\n✅ 评分达标 ({score}/10)，进入综合阶段")
        return "synthesize"
    
    # 关键问题：继续迭代改进
    if feedback_type == "critical_issue" and target_agent != "none":
        print(f"\n🟡 发现关键问题，需要迭代改进 (目标: {target_agent})")
        # 增加迭代计数
        state["iteration_count"] = iteration_count + 1
        return "continue"
    
    # 优化建议：记录但不阻塞
    if feedback_type == "optimization_suggestion":
        print(f"\n🟢 仅需优化建议，进入综合阶段")
        return "synthesize"
    
    return "synthesize"


def route_to_agent(state: ResearchState) -> Literal["collector", "analyst"]:
    """
    根据批判结果路由到对应的Agent
    """
    if not state["feedback_history"]:
        return "collector"
    
    latest_feedback = state["feedback_history"][-1]
    target_agent = latest_feedback.get("target_agent", "none")
    
    if target_agent == "collector":
        return "collector"
    elif target_agent == "analyst":
        return "analyst"
    else:
        return "analyst"  # 默认重新分析


# ============================================================================
# 构建协作图
# ============================================================================

def build_research_graph():
    """构建多Agent协作研究图"""
    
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
    
    # 添加边
    workflow.add_edge("collector", "analyst")
    workflow.add_edge("analyst", "critique")
    workflow.add_edge("critique", "user_proxy")
    
    # 添加条件路由
    workflow.add_conditional_edges(
        "user_proxy",
        should_continue,
        {
            "continue": route_to_agent,  # 继续迭代
            "synthesize": "synthesis",    # 进入综合
            "end": END                     # 结束
        }
    )
    
    # 添加从路由到具体Agent的边
    workflow.add_conditional_edges(
        "user_proxy",
        route_to_agent,
        {
            "collector": "collector",
            "analyst": "analyst"
        }
    )
    
    # 综合节点后结束
    workflow.add_edge("synthesis", END)
    
    # 编译图
    return workflow.compile()


# ============================================================================
# 主入口
# ============================================================================

def run_research(topic: str, max_iterations: int = 3, user_feedback: str = None) -> ResearchState:
    """
    运行研究系统
    
    Args:
        topic: 研究主题
        max_iterations: 最大迭代次数
        user_feedback: 用户反馈（可选）
    
    Returns:
        最终研究状态
    """
    print(f"\n{'='*60}")
    print(f"🔬 复杂问题研究系统启动")
    print(f"{'='*60}")
    print(f"研究主题: {topic}")
    print(f"最大迭代次数: {max_iterations}")
    print(f"{'='*60}\n")
    
    # 初始化状态
    initial_state = ResearchState(
        research_topic=topic,
        user_feedback=user_feedback,
        collection_output=None,
        analysis_output=None,
        critique_output=None,
        synthesis_output=None,
        feedback_history=[],
        iteration_count=1,
        max_iterations=max_iterations,
        decision_history=[],
        final_report=None,
        status="ongoing"
    )
    
    # 构建并运行图
    graph = build_research_graph()
    
    # 运行图并跟踪迭代
    current_state = initial_state
    
    try:
        for output in graph.stream(current_state):
            # 更新迭代计数
            if "critique" in output:
                # 每完成一轮批判，迭代次数+1
                if current_state["iteration_count"] < max_iterations:
                    current_state["iteration_count"] += 1
        
        # 获取最终状态
        final_state = output if output else current_state
        
    except Exception as e:
        print(f"\n❌ 研究过程中出错: {e}")
        final_state = current_state
        final_state["status"] = "failed"
    
    # 输出最终报告
    if final_state.get("final_report"):
        print(f"\n{'='*60}")
        print(f"📄 最终研究报告")
        print(f"{'='*60}\n")
        print(final_state["final_report"])
    
    # 输出决策历史
    print(f"\n{'='*60}")
    print(f"📜 决策历史")
    print(f"{'='*60}")
    for i, decision in enumerate(final_state.get("decision_history", []), 1):
        print(f"{i}. {decision}")
    
    return final_state


# ============================================================================
# Agent构建函数（用于集成）
# ============================================================================

def build_agent(ctx=None):
    """
    构建研究Agent（兼容标准接口）
    
    返回一个 LangGraph 的 CompiledStateGraph 对象，支持 stream 和 invoke
    """
    from langgraph.checkpoint.memory import MemorySaver
    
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
    
    # 添加边
    workflow.add_edge("collector", "analyst")
    workflow.add_edge("analyst", "critique")
    workflow.add_edge("critique", "user_proxy")
    
    # 添加条件路由 - 从 user_proxy 节点
    workflow.add_conditional_edges(
        "user_proxy",
        should_continue,
        {
            "continue": "collector",  # 继续迭代，回到搜集阶段
            "synthesize": "synthesis",  # 进入综合
            "end": END                  # 结束
        }
    )
    
    # 综合节点后结束
    workflow.add_edge("synthesis", END)
    
    # 编译图，添加 checkpointer 支持短期记忆
    return workflow.compile(checkpointer=MemorySaver())


# ============================================================================
# 测试入口
# ============================================================================

if __name__ == "__main__":
    # 测试用例
    result = run_research(
        topic="人工智能在医疗领域的应用现状与未来趋势",
        max_iterations=2
    )
    
    print(f"\n{'='*60}")
    print(f"✅ 研究完成")
    print(f"最终状态: {result['status']}")
    print(f"总迭代次数: {result['iteration_count']}")
    print(f"反馈次数: {len(result['feedback_history'])}")
    print(f"{'='*60}")

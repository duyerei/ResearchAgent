"""
Agent可视化工具
用于生成Agent配置和协作关系的可视化图表
"""

import os
import sys

# 添加项目路径
workspace = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
sys.path.insert(0, workspace)
sys.path.insert(0, os.path.join(workspace, "src"))

def print_ascii_graph():
    """打印ASCII格式的协作图"""
    print("\n" + "="*80)
    print("🤖 多Agent协作系统 - ASCII架构图")
    print("="*80 + "\n")
    
    print("""
                    ┌──────────────────┐
                    │    用户输入        │
                    │  (研究主题)        │
                    └────────┬─────────┘
                             │
                             ▼
                  ┌────────────────────┐
                  │  🔍 信息搜集Agent    │
                  │  - 联网搜索          │
                  │  - 数据质量评估       │
                  │  - 置信度: 0.7       │
                  └────────┬───────────┘
                           │
                           ▼
                  ┌────────────────────┐
                  │  📊 分析Agent        │
                  │  - 深度分析          │
                  │  - 趋势预测          │
                  │  - 置信度: 0.8       │
                  └────────┬───────────┘
                           │
                           ▼
                  ┌────────────────────┐
                  │  🔎 批判Agent        │
                  │  - 逻辑漏洞检测       │
                  │  - 数据偏差识别       │
                  │  - 评分: 1-10        │
                  └────────┬───────────┘
                           │
                           ▼
                  ┌────────────────────┐
                  │  👤 用户代理人Agent   │
                  │  - 判断是否迭代       │
                  │  - 人工介入检查       │
                  └────────┬───────────┘
                           │
                 ┌─────────┴──────────┐
                 │                     │
                 ▼                     ▼
        ┌─────────────────┐   ┌─────────────────┐
        │  继续迭代         │   │  进入综合        │
        │  (继续搜集/分析)   │   │                 │
        └─────────────────┘   └────────┬────────┘
                                        │
                                        ▼
                              ┌──────────────────┐
                              │  📑 综合Agent      │
                              │  - 整合多方观点    │
                              │  - 生成最终报告    │
                              └────────┬─────────┘
                                       │
                                       ▼
                              ┌──────────────────┐
                              │   最终研究报告     │
                              │   (Markdown)      │
                              └──────────────────┘
        """)


def print_mermaid_graph():
    """打印Mermaid格式的流程图"""
    print("\n" + "="*80)
    print("📊 Mermaid流程图（可复制到 https://mermaid.live 查看）")
    print("="*80 + "\n")
    
    mermaid_code = """
```mermaid
graph TD
    Start[用户输入: 研究主题] --> Collector[🔍 信息搜集Agent]
    
    Collector -->|收集数据| Analyst[📊 分析Agent]
    
    Analyst -->|分析结果| Critic[🔎 批判Agent]
    
    Critic -->|批判报告| UserProxy[👤 用户代理人Agent]
    
    UserProxy -->|判断决策| Decision{路由决策}
    
    Decision -->|score < 7<br/>迭代次数 < 3| Collector
    Decision -->|score >= 7| Synthesis[📑 综合Agent]
    Decision -->|达到最大迭代次数| Synthesis
    
    Synthesis --> FinalReport[📄 最终研究报告]
    
    subgraph 反馈循环
        Collector
        Analyst
        Critic
        UserProxy
        Decision
    end
    
    subgraph 反馈类型
        FatalError[🔴 致命错误<br/>立即终止]
        CriticalIssue[🟡 关键问题<br/>触发迭代]
        OptimizationSuggestion[🟢 优化建议<br/>记录不阻塞]
    end
    
    Critic -.-> FatalError
    Critic -.-> CriticalIssue
    Critic -.-> OptimizationSuggestion
    
    style Collector fill:#e1f5ff
    style Analyst fill:#fff4e1
    style Critic fill:#ffe1e1
    style UserProxy fill:#f0e1ff
    style Synthesis fill:#e1ffe1
    style Decision fill:#ffeb3b
```
    """
    
    print(mermaid_code)
    print("\n💡 复制上面的Mermaid代码到 https://mermaid.live 即可查看可视化图表\n")


def print_agent_config():
    """打印Agent详细配置"""
    print("\n" + "="*80)
    print("📋 Agent详细配置信息")
    print("="*80 + "\n")
    
    agents_config = {
        "🔍 信息搜集Agent": {
            "模型": "doubao-seed-1-8-251228",
            "温度": 0.3,
            "主要能力": ["联网搜索", "数据质量评估", "来源可信度验证"],
            "搜索角度": ["最新研究", "数据统计", "专家观点", "案例"],
            "输出": "数据摘要 + 质量评分（1-10分）"
        },
        "📊 分析Agent": {
            "模型": "doubao-seed-2-0-pro-260215",
            "温度": 0.3,
            "主要能力": ["核心发现提取", "趋势预测", "关键洞察", "置信度评估"],
            "分析结构": ["核心发现", "趋势预测", "关键洞察", "数据支撑", "置信度"],
            "输出": "结构化分析报告 + 置信度（0-1）"
        },
        "🔎 批判Agent": {
            "模型": "doubao-seed-2-0-pro-260215",
            "温度": 0.5,
            "主要能力": ["逻辑漏洞检测", "数据偏差识别", "因果关系验证"],
            "反馈类型": {
                "fatal_error": "致命错误 - 立即终止",
                "critical_issue": "关键问题 - 触发迭代",
                "optimization_suggestion": "优化建议 - 记录不阻塞"
            },
            "输出": "批判报告 + 评分（1-10） + 反馈类型"
        },
        "👤 用户代理人Agent": {
            "模型": "doubao-seed-1-8-251228",
            "温度": 0.3,
            "主要能力": ["用户反馈处理", "人工介入判断", "迭代控制"],
            "决策逻辑": {
                "continue": "继续迭代",
                "synthesize": "进入综合",
                "end": "直接结束"
            },
            "输出": "路由决策 + 决策理由"
        },
        "📑 综合Agent": {
            "模型": "doubao-seed-2-0-pro-260215",
            "温度": 0.3,
            "主要能力": ["多方观点整合", "最终报告生成", "局限性说明"],
            "报告结构": ["执行摘要", "背景", "方法", "核心发现", "局限性", "建议"],
            "输出": "最终研究报告（Markdown格式）"
        }
    }
    
    for agent_name, config in agents_config.items():
        print(f"{'─'*80}")
        print(f"### {agent_name}")
        print(f"{'─'*80}")
        for key, value in config.items():
            print(f"\n**{key}:**")
            if isinstance(value, dict):
                for k, v in value.items():
                    print(f"  - {k}: {v}")
            elif isinstance(value, list):
                for item in value:
                    print(f"  - {item}")
            else:
                print(f"  {value}")
        print()


def print_feedback_mechanism():
    """打印反馈机制说明"""
    print("\n" + "="*80)
    print("🔄 反馈循环机制")
    print("="*80 + "\n")
    
    print("""
┌──────────────────────────────────────────────────────────────┐
│                        反馈循环流程                              │
└──────────────────────────────────────────────────────────────┘

迭代 #1:
  信息搜集 → 分析 → 批判 → 用户代理人
                              ↓
                    评分: 5/10 (关键问题)
                    反馈类型: critical_issue
                    目标Agent: collector
                              ↓
                        继续迭代
                              ↓
迭代 #2:
  信息搜集 → 分析 → 批判 → 用户代理人
                              ↓
                    评分: 7/10 (达标)
                    反馈类型: optimization_suggestion
                    目标Agent: none
                              ↓
                      进入综合
                              ↓
                      生成最终报告


反馈类型权重：

  🔴 fatal_error (致命错误)
     └─ 权重: 最高
     └─ 处理: 立即终止并返工
     └─ 示例: 数据造假、逻辑严重错误

  🟡 critical_issue (关键问题)
     └─ 权重: 高
     └─ 处理: 触发迭代改进
     └─ 示例: 样本量不足、数据偏差

  🟢 optimization_suggestion (优化建议)
     └─ 权重: 低
     └─ 处理: 记录但不阻塞
     └─ 示例: 文案润色、格式优化


迭代控制：

  最大迭代次数: 3轮
  评分阈值: 7分（>=7分进入综合）
  强制结束: 达到最大迭代次数后强制进入综合
    """)


def main():
    """主函数"""
    print("\n" + "╔"+"═"*78+"╗")
    print("║" + " "*20 + "🤖 Agent可视化工具" + " "*20 + "║")
    print("╚"+"═"*78+"╝")
    
    # 1. ASCII图
    print_ascii_graph()
    
    # 2. Mermaid图
    print_mermaid_graph()
    
    # 3. Agent配置
    print_agent_config()
    
    # 4. 反馈机制
    print_feedback_mechanism()
    
    print("\n" + "="*80)
    print("✅ 可视化完成！")
    print("="*80)
    print("\n💡 提示:")
    print("  1. ASCII图: 直接在终端查看")
    print("  2. Mermaid图: 复制代码到 https://mermaid.live 查看交互式图表")
    print("  3. Agent配置: 查看各Agent的详细参数和能力")
    print("  4. 反馈机制: 了解系统的迭代控制逻辑")
    print()


if __name__ == "__main__":
    main()

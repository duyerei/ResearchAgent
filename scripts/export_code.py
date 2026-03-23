#!/usr/bin/env python3
"""
代码导出工具
将项目的核心代码打包成一个易于复制的文件
"""

import os
import json
from datetime import datetime

def export_code():
    """导出所有核心代码"""
    
    workspace = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    
    output = []
    output.append("=" * 80)
    output.append("🤖 多Agent协作研究系统 - 完整代码")
    output.append(f"导出时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    output.append("=" * 80)
    output.append("")
    
    # 文件列表
    files_to_export = [
        ("主Agent代码", "src/agents/agent.py"),
        ("模型配置", "config/agent_llm_config.json"),
        ("依赖包列表", "requirements.txt"),
        ("可视化工具", "scripts/visualize_agents.py"),
        ("架构文档", "docs/agent-architecture.md"),
    ]
    
    for title, filepath in files_to_export:
        full_path = os.path.join(workspace, filepath)
        output.append("\n" + "=" * 80)
        output.append(f"📄 {title}")
        output.append(f"路径: {filepath}")
        output.append("=" * 80)
        output.append("")
        
        if os.path.exists(full_path):
            try:
                with open(full_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    # 如果是JSON文件，格式化输出
                    if filepath.endswith('.json'):
                        try:
                            data = json.loads(content)
                            content = json.dumps(data, indent=2, ensure_ascii=False)
                        except:
                            pass
                    output.append(content)
            except Exception as e:
                output.append(f"❌ 读取失败: {e}")
        else:
            output.append(f"⚠️  文件不存在: {filepath}")
    
    # 添加使用说明
    output.append("\n" + "=" * 80)
    output.append("📖 使用说明")
    output.append("=" * 80)
    output.append("""
1. 创建项目目录结构：
   mkdir -p my-research-agent/{src/agents,config,docs,scripts}

2. 复制对应文件到相应目录：
   - agent.py → src/agents/
   - agent_llm_config.json → config/
   - requirements.txt → 项目根目录
   - visualize_agents.py → scripts/
   - agent-architecture.md → docs/

3. 安装依赖：
   pip install -r requirements.txt

4. 配置环境变量（可选）：
   export COZE_WORKLOAD_IDENTITY_API_KEY="your_api_key"
   export COZE_INTEGRATION_MODEL_BASE_URL="your_base_url"

5. 运行可视化工具：
   python scripts/visualize_agents.py

6. 启动服务：
   python -m src.main

注意：
- 本项目依赖 coze-coding-dev-sdk 和 langgraph
- 需要配置 API Key 才能使用模型服务
- 详见 docs/agent-architecture.md
""")
    
    return "\n".join(output)


def save_to_file(content, output_file="/tmp/research_agent_code.txt"):
    """保存到文件"""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ 代码已导出到: {output_file}")
    print(f"   文件大小: {len(content)} 字符")
    return output_file


if __name__ == "__main__":
    content = export_code()
    output_file = save_to_file(content)
    
    # 也输出到控制台（前200行预览）
    print("\n" + "=" * 80)
    print("📄 代码预览（前200行）")
    print("=" * 80)
    lines = content.split("\n")
    for line in lines[:200]:
        print(line)
    
    if len(lines) > 200:
        print(f"\n... 省略了 {len(lines) - 200} 行 ...")
        print(f"\n💡 完整代码已保存到: {output_file}")
        print("   使用以下命令查看完整内容:")
        print(f"   cat {output_file}")
        print(f"   # 或复制到剪贴板:")
        print(f"   # macOS: cat {output_file} | pbcopy")
        print(f"   # Linux: cat {output_file} | xclip -selection clipboard")

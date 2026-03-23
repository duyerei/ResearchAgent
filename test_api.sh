#!/bin/bash

# ========================================
# 🚀 一键测试脚本 - 多Agent协作研究系统
# ========================================
# 
# 使用方法：
# 1. 将 YOUR_TOKEN 替换为您的实际API Token
# 2. 运行此脚本：bash test_api.sh
#

# ========================================
# 配置区域 - 请修改以下内容
# ========================================

# API Token（必填！请替换为您实际的Token）
API_TOKEN="YOUR_TOKEN"

# 研究主题（可修改为您感兴趣的主题）
RESEARCH_TOPIC="人工智能在医疗领域的应用现状"

# ========================================
# 不要修改以下内容
# ========================================

API_URL="https://r9mmbvnzg3.coze.site/stream_run"

echo "=================================="
echo "🔬 多Agent协作研究系统"
echo "=================================="
echo ""
echo "📡 API地址: $API_URL"
echo "📝 研究主题: $RESEARCH_TOPIC"
echo ""

# 检查Token是否已配置
if [ "$API_TOKEN" = "YOUR_TOKEN" ]; then
    echo "❌ 错误：请先配置您的API Token！"
    echo ""
    echo "请编辑此文件，将 YOUR_TOKEN 替换为您的实际Token"
    echo "Token获取方法："
    echo "1. 在部署页面点击 'API Token' 按钮"
    echo "2. 复制显示的Token"
    echo "3. 粘贴到本文件的 API_TOKEN 变量中"
    echo ""
    exit 1
fi

echo "🚀 正在发送请求..."
echo "⏱️  请等待1-3分钟..."
echo ""
echo "=================================="
echo ""

# 发送请求
curl -X POST "$API_URL" \
  -H "Authorization: Bearer $API_TOKEN" \
  -H "Content-Type: application/json" \
  --no-buffer \
  -d '{
    "content": {
        "query": {
            "prompt": [
                {
                    "type": "text",
                    "content": {
                        "text": "'"$RESEARCH_TOPIC"'"
                    }
                }
            ]
        }
    },
    "type": "query",
    "session_id": "test_session_001",
    "project_id": 7620342033286283299
  }'

echo ""
echo ""
echo "=================================="
echo "✅ 请求已完成"
echo "=================================="

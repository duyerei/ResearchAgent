#!/bin/bash

# ========================================
# 🚀 快速测试脚本 - 多Agent协作研究系统
# ========================================
# 
# 使用方法：
# 1. 将 YOUR_TOKEN 替换为您的实际API Token
# 2. 将 您的研究主题 替换为您想研究的内容
# 3. 运行此脚本：bash quick_test.sh
#

# 配置您的Token（必填）
API_TOKEN="YOUR_TOKEN"

# 配置API地址
API_URL="https://r9mmbvnzg3.coze.site/stream_run"

# 配置研究主题（可修改）
RESEARCH_TOPIC="人工智能在医疗领域的应用现状"

# ========================================
# 不要修改下面的内容
# ========================================

echo "=================================="
echo "🔬 多Agent协作研究系统"
echo "=================================="
echo ""
echo "研究主题: $RESEARCH_TOPIC"
echo ""
echo "正在发送请求..."
echo ""

# 发送请求
curl --location --request POST "$API_URL" \
  --header "Authorization: Bearer $API_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{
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

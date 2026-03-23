#!/bin/bash

# ========================================
# 📦 代码打包脚本
# ========================================

echo "正在打包项目代码..."

# 创建临时目录
mkdir -p /tmp/research-agent-package

# 复制项目文件（排除虚拟环境和缓存）
rsync -av --exclude='venv' \
          --exclude='__pycache__' \
          --exclude='.venv' \
          --exclude='*.pyc' \
          --exclude='.git' \
          --exclude='*.egg-info' \
          --exclude='logs' \
          --exclude='.env' \
          /workspace/projects/ /tmp/research-agent-package/ResearchAgent/

# 创建压缩包
cd /tmp/research-agent-package
tar -czf /tmp/ResearchAgent.tar.gz ResearchAgent/

echo "✅ 打包完成！"
echo "📦 文件位置：/tmp/ResearchAgent.tar.gz"
echo ""
echo "请下载此文件到您的电脑，然后执行推送步骤。"

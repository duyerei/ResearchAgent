#!/bin/bash

# ========================================
# 🚀 Linux/macOS 本地部署脚本
# ========================================
# 使用方法：bash start_local.sh

echo "=================================="
echo "🏠 多Agent研究系统 - 本地部署"
echo "=================================="
echo ""

# 颜色定义
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# 检查Python版本
echo -e "${YELLOW}📋 步骤1：检查Python版本...${NC}"
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
else
    PYTHON_CMD=python
fi

PYTHON_VERSION=$($PYTHON_CMD --version 2>&1)
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ 错误：未检测到Python，请先安装Python 3.9-3.11${NC}"
    echo -e "${YELLOW}下载地址：https://www.python.org/downloads/${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Python版本：$PYTHON_VERSION${NC}"

# 检查虚拟环境
echo ""
echo -e "${YELLOW}📋 步骤2：设置虚拟环境...${NC}"
if [ ! -d "venv" ]; then
    echo "   创建虚拟环境..."
    $PYTHON_CMD -m venv venv
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ 创建虚拟环境失败${NC}"
        exit 1
    fi
fi

# 激活虚拟环境
echo "   激活虚拟环境..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ 激活虚拟环境失败${NC}"
    exit 1
fi
echo -e "${GREEN}✅ 虚拟环境已激活${NC}"

# 安装依赖
echo ""
echo -e "${YELLOW}📋 步骤3：安装依赖（可能需要几分钟）...${NC}"
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple --quiet 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "${YELLOW}清华源安装失败，尝试使用默认源...${NC}"
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ 依赖安装失败${NC}"
        exit 1
    fi
fi
echo -e "${GREEN}✅ 依赖安装完成${NC}"

# 检查环境变量
echo ""
echo -e "${YELLOW}📋 步骤4：检查环境变量...${NC}"
if [ -z "$COZE_WORKLOAD_IDENTITY_API_KEY" ]; then
    echo -e "${YELLOW}⚠️  警告：未检测到API Token${NC}"
    echo ""
    echo -e "${YELLOW}请设置环境变量：${NC}"
    echo -e "${CYAN}  export COZE_WORKLOAD_IDENTITY_API_KEY=\"yjh-your-token\"${NC}"
    echo ""
    read -p "请输入您的API Token（格式：yjh-xxx）: " token
    if [[ $token =~ ^yjh- ]]; then
        export COZE_WORKLOAD_IDENTITY_API_KEY="$token"
        echo -e "${GREEN}✅ API Token已设置${NC}"
    else
        echo -e "${RED}❌ Token格式不正确，必须以 yjh- 开头${NC}"
        echo -e "${YELLOW}请在启动服务前设置环境变量：${NC}"
        echo -e "${CYAN}  export COZE_WORKLOAD_IDENTITY_API_KEY=\"yjh-your-token\"${NC}"
        exit 1
    fi
else
    echo -e "${GREEN}✅ API Token已配置${NC}"
fi

# 设置工作目录
export COZE_WORKSPACE_PATH="$(pwd)"
export COZE_INTEGRATION_MODEL_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
echo -e "${GREEN}✅ 工作目录已设置：$COZE_WORKSPACE_PATH${NC}"

# 启动服务
echo ""
echo "=================================="
echo -e "${GREEN}🚀 启动服务...${NC}"
echo "=================================="
echo ""
echo -e "${YELLOW}服务地址：http://localhost:5000${NC}"
echo -e "${YELLOW}健康检查：http://localhost:5000/health${NC}"
echo ""
echo -e "${CYAN}按 Ctrl+C 停止服务${NC}"
echo ""

# 启动
cd src
python main.py

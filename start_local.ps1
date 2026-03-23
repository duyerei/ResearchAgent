# ========================================
# 🚀 Windows 本地部署脚本
# ========================================
# 使用方法：在PowerShell中运行 .\start_local.ps1

Write-Host "==================================" -ForegroundColor Cyan
Write-Host "🏠 多Agent研究系统 - 本地部署" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

# 检查Python版本
Write-Host "📋 步骤1：检查Python版本..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ 错误：未检测到Python，请先安装Python 3.9-3.11" -ForegroundColor Red
    Write-Host "下载地址：https://www.python.org/downloads/" -ForegroundColor Yellow
    exit 1
}
Write-Host "✅ Python版本：$pythonVersion" -ForegroundColor Green

# 检查虚拟环境
Write-Host ""
Write-Host "📋 步骤2：设置虚拟环境..." -ForegroundColor Yellow
if (-not (Test-Path "venv")) {
    Write-Host "   创建虚拟环境..." -ForegroundColor Gray
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ 创建虚拟环境失败" -ForegroundColor Red
        exit 1
    }
}

# 激活虚拟环境
Write-Host "   激活虚拟环境..." -ForegroundColor Gray
.\venv\Scripts\Activate.ps1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ 激活虚拟环境失败" -ForegroundColor Red
    exit 1
}
Write-Host "✅ 虚拟环境已激活" -ForegroundColor Green

# 安装依赖
Write-Host ""
Write-Host "📋 步骤3：安装依赖（可能需要几分钟）..." -ForegroundColor Yellow
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple --quiet
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ 依赖安装失败，尝试使用默认源..." -ForegroundColor Yellow
    pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ 依赖安装失败" -ForegroundColor Red
        exit 1
    }
}
Write-Host "✅ 依赖安装完成" -ForegroundColor Green

# 检查环境变量
Write-Host ""
Write-Host "📋 步骤4：检查环境变量..." -ForegroundColor Yellow
if (-not $env:COZE_WORKLOAD_IDENTITY_API_KEY) {
    Write-Host "⚠️  警告：未检测到API Token" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "请设置环境变量：" -ForegroundColor Yellow
    Write-Host '  $env:COZE_WORKLOAD_IDENTITY_API_KEY="yjh-your-token"' -ForegroundColor Cyan
    Write-Host ""
    $token = Read-Host "请输入您的API Token（格式：yjh-xxx）"
    if ($token -match "^yjh-") {
        $env:COZE_WORKLOAD_IDENTITY_API_KEY = $token
        Write-Host "✅ API Token已设置" -ForegroundColor Green
    } else {
        Write-Host "❌ Token格式不正确，必须以 yjh- 开头" -ForegroundColor Red
        Write-Host "请在启动服务前设置环境变量：" -ForegroundColor Yellow
        Write-Host '  $env:COZE_WORKLOAD_IDENTITY_API_KEY="yjh-your-token"' -ForegroundColor Cyan
        exit 1
    }
} else {
    Write-Host "✅ API Token已配置" -ForegroundColor Green
}

# 设置工作目录
$env:COZE_WORKSPACE_PATH = $PWD.Path
$env:COZE_INTEGRATION_MODEL_BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"
Write-Host "✅ 工作目录已设置：$($env:COZE_WORKSPACE_PATH)" -ForegroundColor Green

# 启动服务
Write-Host ""
Write-Host "==================================" -ForegroundColor Cyan
Write-Host "🚀 启动服务..." -ForegroundColor Green
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "服务地址：http://localhost:5000" -ForegroundColor Yellow
Write-Host "健康检查：http://localhost:5000/health" -ForegroundColor Yellow
Write-Host ""
Write-Host "按 Ctrl+C 停止服务" -ForegroundColor Gray
Write-Host ""

# 启动
Set-Location src
python main.py

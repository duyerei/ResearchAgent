# ========================================
# 🚀 Windows PowerShell 测试脚本
# ========================================
# 
# 使用方法：
# 1. 将 YOUR_TOKEN 替换为您的实际API Token
# 2. 在PowerShell中运行：.\test_api.ps1
#

# ========================================
# 配置区域 - 请修改以下内容
# ========================================

# API Token（必填！请替换为您实际的Token）
$API_TOKEN = "YOUR_TOKEN"

# 研究主题（可修改为您感兴趣的主题）
$RESEARCH_TOPIC = "人工智能在医疗领域的应用现状"

# ========================================
# 不要修改以下内容
# ========================================

$API_URL = "https://r9mmbvnzg3.coze.site/stream_run"

Write-Host "==================================" -ForegroundColor Cyan
Write-Host "🔬 多Agent协作研究系统" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📡 API地址: $API_URL"
Write-Host "📝 研究主题: $RESEARCH_TOPIC"
Write-Host ""

# 检查Token是否已配置
if ($API_TOKEN -eq "YOUR_TOKEN") {
    Write-Host "❌ 错误：请先配置您的API Token！" -ForegroundColor Red
    Write-Host ""
    Write-Host "请编辑此文件，将 YOUR_TOKEN 替换为您的实际Token"
    Write-Host "Token获取方法："
    Write-Host "1. 在部署页面点击 'API Token' 按钮"
    Write-Host "2. 复制显示的Token"
    Write-Host "3. 粘贴到本文件的 API_TOKEN 变量中"
    Write-Host ""
    exit 1
}

Write-Host "🚀 正在发送请求..." -ForegroundColor Yellow
Write-Host "⏱️  请等待1-3分钟..." -ForegroundColor Yellow
Write-Host ""
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

# 构建请求体
$body = @{
    content = @{
        query = @{
            prompt = @(
                @{
                    type = "text"
                    content = @{
                        text = $RESEARCH_TOPIC
                    }
                }
            )
        }
    }
    type = "query"
    session_id = "test_session_001"
    project_id = 7620342033286283299
} | ConvertTo-Json -Depth 10

# 设置请求头
$headers = @{
    "Authorization" = "Bearer $API_TOKEN"
    "Content-Type" = "application/json"
}

try {
    # 发送请求
    $response = Invoke-RestMethod -Uri $API_URL -Method Post -Headers $headers -Body $body -TimeoutSec 300
    
    Write-Host ""
    Write-Host "==================================" -ForegroundColor Green
    Write-Host "✅ 请求成功！" -ForegroundColor Green
    Write-Host "==================================" -ForegroundColor Green
    Write-Host ""
    
    # 输出响应
    $response | ConvertTo-Json -Depth 10
    
} catch {
    Write-Host ""
    Write-Host "==================================" -ForegroundColor Red
    Write-Host "❌ 请求失败" -ForegroundColor Red
    Write-Host "==================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "错误信息：" $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "响应内容：" $_.ErrorDetails.Message -ForegroundColor Red
    Write-Host ""
    
    # 提供故障排查建议
    Write-Host "🔍 故障排查建议：" -ForegroundColor Yellow
    Write-Host "1. 检查Token是否正确（包含 yjh- 前缀）" -ForegroundColor Yellow
    Write-Host "2. 检查网络连接是否正常" -ForegroundColor Yellow
    Write-Host "3. 检查是否需要配置代理" -ForegroundColor Yellow
    Write-Host "4. 尝试使用其他网络环境测试" -ForegroundColor Yellow
}

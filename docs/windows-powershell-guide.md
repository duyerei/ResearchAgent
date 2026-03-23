# Windows PowerShell 测试指南

## 🎯 方案一：使用PowerShell脚本（推荐）

### 步骤 1：编辑脚本
右键点击 `test_api.ps1`，选择"编辑"或使用记事本打开

### 步骤 2：替换Token
找到第 13 行：
```powershell
$API_TOKEN = "YOUR_TOKEN"
```
替换为：
```powershell
$API_TOKEN = "yjh-您的实际Token"
```

### 步骤 3：运行脚本
```powershell
.\test_api.ps1
```

如果遇到权限错误，先执行：
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 🎯 方案二：直接复制命令执行

**复制以下命令到PowerShell中运行**（记得替换Token）：

```powershell
# 设置变量（请替换 YOUR_TOKEN）
$token = "YOUR_TOKEN"
$topic = "人工智能在医疗领域的应用现状"

# 构建请求
$headers = @{
    "Authorization" = "Bearer $token"
    "Content-Type" = "application/json"
}

$body = @{
    content = @{
        query = @{
            prompt = @(
                @{
                    type = "text"
                    content = @{
                        text = $topic
                    }
                }
            )
        }
    }
    type = "query"
    session_id = "test001"
    project_id = 7620342033286283299
} | ConvertTo-Json -Depth 10

# 发送请求
try {
    Write-Host "正在发送请求，请等待..." -ForegroundColor Yellow
    $response = Invoke-RestMethod -Uri "https://r9mmbvnzg3.coze.site/stream_run" -Method Post -Headers $headers -Body $body -TimeoutSec 300
    Write-Host "成功！" -ForegroundColor Green
    $response | ConvertTo-Json -Depth 10
} catch {
    Write-Host "错误：$($_.Exception.Message)" -ForegroundColor Red
    if ($_.ErrorDetails) {
        Write-Host "详情：$($_.ErrorDetails.Message)" -ForegroundColor Red
    }
}
```

---

## 🎯 方案三：使用curl（Windows自带）

**注意**：Windows PowerShell中的curl是别名，实际调用的是`Invoke-WebRequest`

```powershell
# 方法1：使用curl.exe（注意.exe后缀）
$token = "YOUR_TOKEN"
$body = @"
{
  "content": {
    "query": {
      "prompt": [{"type": "text", "content": {"text": "人工智能在医疗领域的应用现状"}}]
    }
  },
  "type": "query",
  "session_id": "test001",
  "project_id": 7620342033286283299
}
"@

curl.exe -X POST "https://r9mmbvnzg3.coze.site/stream_run" `
  -H "Authorization: Bearer $token" `
  -H "Content-Type: application/json" `
  -d $body
```

---

## ⚠️ 常见问题

### 问题1：执行策略限制
```
无法加载文件，因为在此系统上禁止运行脚本
```
**解决**：
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 问题2：网络连接失败
**解决**：
```powershell
# 检查网络
Test-NetConnection r9mmbvnzg3.coze.site -Port 443

# 如果需要配置代理
[System.Net.WebRequest]::DefaultWebProxy = New-Object System.Net.WebProxy("http://代理地址:端口")
```

### 问题3：SSL证书问题
**解决**（仅测试环境）：
```powershell
add-type @"
using System.Net;
using System.Security.Cryptography.X509Certificates;
public class TrustAllCertsPolicy : ICertificatePolicy {
    public bool CheckValidationResult(
        ServicePoint srvPoint, X509Certificate certificate,
        WebRequest request, int certificateProblem) {
        return true;
    }
}
"@
[System.Net.ServicePointManager]::CertificatePolicy = New-Object TrustAllCertsPolicy
```

---

## ✅ 验证Token格式

您的Token应该类似：
```
yjh-abc123xyz456...
```

在代码中：
```powershell
$token = "yjh-abc123xyz456..."
```

Authorization头会自动生成为：
```
Authorization: Bearer yjh-abc123xyz456...
```

---

## 📞 还是不行？

请提供以下信息：
1. 完整的错误信息截图
2. 您的网络环境（公司网络/家庭网络/VPN？）
3. 是否需要配置代理访问外网

我会根据具体情况调整方案！

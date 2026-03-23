# 🏠 本地部署快速指南

## 📦 前置要求

- Python 3.9-3.11
- API Token（从Coze平台获取）

---

## 🚀 一键启动

### Windows用户

```powershell
# 直接运行
.\start_local.ps1
```

### Linux/macOS用户

```bash
# 添加执行权限
chmod +x start_local.sh

# 运行
./start_local.sh
```

---

## 🔧 手动部署

### 1️⃣ 创建虚拟环境

**Windows**：
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**Linux/macOS**：
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2️⃣ 安装依赖

```bash
pip install -r requirements.txt
```

### 3️⃣ 配置Token

**Windows PowerShell**：
```powershell
$env:COZE_WORKLOAD_IDENTITY_API_KEY="yjh-your-token-here"
```

**Linux/macOS**：
```bash
export COZE_WORKLOAD_IDENTITY_API_KEY="yjh-your-token-here"
```

### 4️⃣ 启动服务

```bash
python src/main.py
```

---

## 🧪 测试

### 健康检查

```bash
# Windows PowerShell
Invoke-RestMethod -Uri "http://localhost:5000/health"

# curl
curl http://localhost:5000/health
```

### 发送研究请求

```powershell
# Windows PowerShell
$body = @{
    content = @{
        query = @{
            prompt = @(@{type="text"; content=@{text="人工智能在医疗领域的应用现状"}})
        }
    }
    type = "query"
    session_id = "test001"
    project_id = 7620342033286283299
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "http://localhost:5000/stream_run" -Method Post -ContentType "application/json" -Body $body
```

```bash
# curl
curl -X POST "http://localhost:5000/stream_run" \
  -H "Content-Type: application/json" \
  -d '{"content":{"query":{"prompt":[{"type":"text","content":{"text":"人工智能在医疗领域的应用现状"}}]}},"type":"query","session_id":"test001","project_id":7620342033286283299}'
```

---

## 📖 详细文档

- [完整部署指南](docs/local-deployment-guide.md)
- [Windows PowerShell测试指南](docs/windows-powershell-guide.md)
- [故障排查手册](docs/troubleshooting.md)

---

## ✅ 部署检查清单

- [ ] Python版本正确（3.9-3.11）
- [ ] 虚拟环境已激活
- [ ] 依赖已安装
- [ ] API Token已配置
- [ ] 服务启动成功
- [ ] 健康检查通过

---

## ❓ 常见问题

**Q: Python版本不对？**
A: 安装Python 3.10，或使用pyenv管理多版本

**Q: 端口被占用？**
A: 修改端口 `python src/main.py -p 8000`

**Q: Token无效？**
A: 确认Token以`yjh-`开头，且未过期

**Q: 网络连接失败？**
A: 检查网络，如需代理请设置HTTP_PROXY环境变量

---

## 🆘 获取帮助

遇到问题请查看日志：
```bash
# 日志位置
tail -f /app/work/logs/bypass/app.log  # Linux/macOS
Get-Content logs\app.log -Wait        # Windows
```

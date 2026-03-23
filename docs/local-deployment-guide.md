# 🏠 本地部署指南

## 📋 环境要求

| 项目 | 要求 |
|------|------|
| **操作系统** | Windows 10/11, macOS, Linux |
| **Python** | 3.9 - 3.11（推荐3.10） |
| **内存** | 至少4GB RAM |
| **磁盘** | 至少2GB可用空间 |
| **网络** | 能访问外网（调用AI模型和搜索API） |

---

## 🚀 快速部署（5分钟）

### Windows用户

```powershell
# 1. 检查Python版本
python --version  # 需要3.9-3.11

# 2. 创建虚拟环境
python -m venv venv

# 3. 激活虚拟环境
.\venv\Scripts\activate

# 4. 安装依赖
pip install -r requirements.txt

# 5. 配置环境变量（创建.env文件）
# 见下方配置说明

# 6. 启动服务
python src/main.py

# 7. 测试
Invoke-RestMethod -Uri "http://localhost:5000/health"
```

### macOS/Linux用户

```bash
# 1. 检查Python版本
python3 --version  # 需要3.9-3.11

# 2. 创建虚拟环境
python3 -m venv venv

# 3. 激活虚拟环境
source venv/bin/activate

# 4. 安装依赖
pip install -r requirements.txt

# 5. 配置环境变量（创建.env文件）
# 见下方配置说明

# 6. 启动服务
python src/main.py

# 7. 测试
curl http://localhost:5000/health
```

---

## ⚙️ 配置环境变量

### 方式一：创建.env文件（推荐）

在项目根目录创建`.env`文件：

```bash
# ========================================
# 必需配置
# ========================================

# API Token（从Coze平台获取）
COZE_WORKLOAD_IDENTITY_API_KEY=yjh-your-api-token-here

# 模型服务地址（固定值，无需修改）
COZE_INTEGRATION_MODEL_BASE_URL=https://ark.cn-beijing.volces.com/api/v3

# 工作目录路径（自动设置，无需修改）
COZE_WORKSPACE_PATH=/path/to/your/project

# ========================================
# 可选配置
# ========================================

# 日志级别（默认INFO）
LOG_LEVEL=INFO

# 服务端口（默认5000）
PORT=5000

# 调试模式（默认false）
DEBUG=false
```

### 方式二：系统环境变量

**Windows PowerShell**：
```powershell
$env:COZE_WORKLOAD_IDENTITY_API_KEY="yjh-your-api-token-here"
$env:COZE_INTEGRATION_MODEL_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
```

**Windows CMD**：
```cmd
set COZE_WORKLOAD_IDENTITY_API_KEY=yjh-your-api-token-here
set COZE_INTEGRATION_MODEL_BASE_URL=https://ark.cn-beijing.volces.com/api/v3
```

**macOS/Linux**：
```bash
export COZE_WORKLOAD_IDENTITY_API_KEY="yjh-your-api-token-here"
export COZE_INTEGRATION_MODEL_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
```

---

## 📝 获取API Token

### 步骤1：访问Coze平台
访问：https://www.coze.cn/

### 步骤2：创建应用
1. 登录后进入"工作空间"
2. 点击"创建Bot"
3. 选择"API调用"模式

### 步骤3：获取Token
1. 进入应用详情页
2. 点击"API Token"
3. 复制Token（格式：`yjh-xxx`）

---

## 🧪 本地测试

### 测试1：健康检查

```bash
# Windows PowerShell
Invoke-RestMethod -Uri "http://localhost:5000/health"

# curl
curl http://localhost:5000/health
```

**预期响应**：
```json
{
  "status": "ok",
  "message": "Service is running"
}
```

### 测试2：发送研究请求

**Windows PowerShell**：
```powershell
$body = @{
    content = @{
        query = @{
            prompt = @(
                @{
                    type = "text"
                    content = @{
                        text = "人工智能在医疗领域的应用现状"
                    }
                }
            )
        }
    }
    type = "query"
    session_id = "test001"
    project_id = 7620342033286283299
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "http://localhost:5000/stream_run" `
  -Method Post `
  -ContentType "application/json" `
  -Body $body
```

**curl**：
```bash
curl -X POST "http://localhost:5000/stream_run" \
  -H "Content-Type: application/json" \
  -d '{
    "content": {
        "query": {
            "prompt": [{"type": "text", "content": {"text": "人工智能在医疗领域的应用现状"}}]
        }
    },
    "type": "query",
    "session_id": "test001",
    "project_id": 7620342033286283299
  }'
```

---

## 🔧 常见问题

### 问题1：Python版本不匹配

**错误**：
```
Python version 3.12.x is not supported
```

**解决**：
1. 安装Python 3.10（推荐）
2. 使用pyenv管理多版本：
   ```bash
   # 安装pyenv
   pip install pyenv-win  # Windows
   brew install pyenv     # macOS
   
   # 安装Python 3.10
   pyenv install 3.10.13
   
   # 使用Python 3.10
   pyenv local 3.10.13
   ```

---

### 问题2：依赖安装失败

**错误**：
```
Failed building wheel for xxx
```

**解决**：
```bash
# 升级pip
pip install --upgrade pip

# 安装编译工具（Windows）
# 下载并安装：https://visualstudio.microsoft.com/visual-cpp-build-tools/

# 使用国内镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

---

### 问题3：端口被占用

**错误**：
```
OSError: [Errno 10048] error while attempting to bind on address ('0.0.0.0', 5000)
```

**解决**：
```bash
# 方式1：修改端口
python src/main.py -p 8000

# 方式2：Windows查找并关闭占用进程
netstat -ano | findstr :5000
taskkill /PID <进程ID> /F

# 方式3：macOS/Linux
lsof -ti:5000 | xargs kill -9
```

---

### 问题4：API Token无效

**错误**：
```
401 Unauthorized
```

**解决**：
1. 检查Token格式（必须以`yjh-`开头）
2. 检查Token是否过期
3. 确认环境变量已正确设置：
   ```bash
   # Windows PowerShell
   echo $env:COZE_WORKLOAD_IDENTITY_API_KEY
   
   # macOS/Linux
   echo $COZE_WORKLOAD_IDENTITY_API_KEY
   ```

---

### 问题5：网络连接失败

**错误**：
```
ConnectionError: Failed to connect to ark.cn-beijing.volces.com
```

**解决**：
```bash
# 检查网络
ping ark.cn-beijing.volces.com

# 如果需要代理
export HTTP_PROXY="http://proxy.example.com:8080"
export HTTPS_PROXY="http://proxy.example.com:8080"

# 或在Python中设置
import os
os.environ['HTTP_PROXY'] = 'http://proxy.example.com:8080'
os.environ['HTTPS_PROXY'] = 'http://proxy.example.com:8080'
```

---

## 🎯 生产环境部署建议

### 使用Gunicorn（Linux/macOS）

```bash
# 安装Gunicorn
pip install gunicorn

# 启动（4个工作进程）
gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:5000
```

### 使用Docker

**Dockerfile**：
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "src/main.py"]
```

**构建并运行**：
```bash
# 构建镜像
docker build -t multi-agent-research .

# 运行容器
docker run -d \
  -p 5000:5000 \
  -e COZE_WORKLOAD_IDENTITY_API_KEY=yjh-your-token \
  multi-agent-research
```

---

## 📊 监控和日志

### 查看日志

```bash
# 实时日志
tail -f /app/work/logs/bypass/app.log

# Windows PowerShell
Get-Content -Path "logs\app.log" -Wait
```

### 日志位置

- **日志文件**：`/app/work/logs/bypass/app.log`
- **日志级别**：INFO（可通过环境变量修改）
- **日志轮转**：每个文件最大100MB，保留5个备份

---

## 🔄 更新和重启

### 更新代码

```bash
# 1. 拉取最新代码
git pull

# 2. 更新依赖
pip install -r requirements.txt --upgrade

# 3. 重启服务
# Ctrl+C 停止当前服务
python src/main.py
```

### 自动重启（开发模式）

```bash
# 使用--reload参数（代码修改后自动重启）
python src/main.py
```

---

## ✅ 部署检查清单

- [ ] Python 3.9-3.11已安装
- [ ] 虚拟环境已创建并激活
- [ ] 所有依赖已安装
- [ ] API Token已配置
- [ ] 服务成功启动在localhost:5000
- [ ] 健康检查接口返回正常
- [ ] 研究请求测试成功

---

## 🆘 获取帮助

如果遇到问题：
1. 查看日志：`/app/work/logs/bypass/app.log`
2. 检查环境变量是否正确设置
3. 确认网络连接正常
4. 提交Issue（附带完整错误信息和日志）

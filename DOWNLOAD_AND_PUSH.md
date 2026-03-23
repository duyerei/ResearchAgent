# 🚀 推送代码到GitHub指南

## 方式一：在本地电脑操作（推荐）⭐⭐⭐

### 步骤1：下载项目代码

**方法A：下载ZIP压缩包**
```bash
# 在沙箱环境执行打包
cd /workspace/projects
tar -czf /tmp/ResearchAgent.tar.gz \
  --exclude='venv' \
  --exclude='__pycache__' \
  --exclude='.git' \
  --exclude='*.pyc' \
  --exclude='*.egg-info' \
  --exclude='logs' \
  --exclude='.env' \
  .
```

**方法B：直接克隆（如果您有Git）**
```bash
# 如果项目已推送到GitHub，可以直接克隆
git clone https://github.com/duyerei/ResearchAgent.git
```

### 步骤2：在本地推送到GitHub

```bash
# 1. 解压下载的代码（如果下载了压缩包）
tar -xzf ResearchAgent.tar.gz
cd ResearchAgent

# 2. 初始化Git（如果是新解压的代码）
git init
git add .
git commit -m "feat: 初始化多Agent协作研究系统"

# 3. 添加远程仓库
git remote add origin https://github.com/duyerei/ResearchAgent.git

# 4. 推送到GitHub
git branch -M main
git push -u origin main
```

---

## 方式二：使用Git Bundle（推荐）⭐⭐⭐

### 在沙箱环境创建Bundle文件

```bash
# 创建Git Bundle（包含完整Git历史）
cd /workspace/projects
git bundle create /tmp/ResearchAgent.bundle --all
```

### 在您的电脑上使用Bundle

```bash
# 1. 下载 ResearchAgent.bundle 文件
# 2. 从bundle克隆
git clone ResearchAgent.bundle ResearchAgent
cd ResearchAgent

# 3. 添加GitHub远程仓库
git remote set-url origin https://github.com/duyerei/ResearchAgent.git

# 4. 推送到GitHub
git push -u origin main
```

---

## 认证方式

推送时需要认证，选择以下方式之一：

### 方式A：Personal Access Token（HTTPS）

```bash
# 推送时输入：
# Username: duyerei
# Password: ghp_xxxxxxxxxxxx（您的Token）
```

**获取Token**: https://github.com/settings/tokens/new

### 方式B：SSH密钥（推荐）

```bash
# 1. 生成SSH密钥
ssh-keygen -t ed25519 -C "240880772@qq.com"

# 2. 查看并复制公钥
cat ~/.ssh/id_ed25519.pub

# 3. 添加到GitHub
# 访问：https://github.com/settings/ssh/new

# 4. 使用SSH地址
git remote set-url origin git@github.com:duyerei/ResearchAgent.git
git push -u origin main
```

---

## 完整命令清单

```bash
# ===== 在沙箱环境 =====
cd /workspace/projects
git bundle create ResearchAgent.bundle --all
# 下载 ResearchAgent.bundle 文件

# ===== 在您的本地电脑 =====
# 从bundle克隆
git clone ResearchAgent.bundle ResearchAgent
cd ResearchAgent

# 配置用户信息
git config user.name "duyerei"
git config user.email "240880772@qq.com"

# 设置远程仓库
git remote set-url origin https://github.com/duyerei/ResearchAgent.git

# 推送
git push -u origin main
```

---

## 需要帮助？

告诉我您选择哪种方式：
1. 生成Bundle文件（推荐）
2. 生成ZIP压缩包
3. 其他方式

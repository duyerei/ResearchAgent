# 📤 Git上传指南

## 当前状态

✅ Git仓库已初始化
✅ 代码已提交（5次提交）
✅ .gitignore已配置

---

## 🚀 推送到GitHub/GitLab

### 方式一：创建新仓库并推送（推荐）

#### 步骤1：在GitHub创建仓库

1. 访问：https://github.com/new
2. 填写仓库信息：
   - Repository name: `multi-agent-research-system`
   - Description: `多Agent协作研究系统 - 支持信息搜集、分析、批判、综合的完整研究流程`
   - 选择：Public（公开）或 Private（私有）
   - ❌ **不要**勾选 "Add a README file"
   - ❌ **不要**勾选 "Add .gitignore"
   - ❌ **不要**勾选 "Choose a license"
3. 点击 "Create repository"

#### 步骤2：添加远程仓库并推送

GitHub会显示推送命令，或者使用以下命令：

```bash
# 添加远程仓库（替换为您的仓库地址）
git remote add origin https://github.com/YOUR_USERNAME/multi-agent-research-system.git

# 推送代码到main分支
git push -u origin main

# 如果使用SSH（推荐）
git remote add origin git@github.com:YOUR_USERNAME/multi-agent-research-system.git
git push -u origin main
```

---

### 方式二：推送到现有仓库

如果您已有仓库地址：

```bash
# 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 推送代码
git push -u origin main
```

---

### 方式三：推送到GitLab

```bash
# 添加GitLab远程仓库
git remote add origin https://gitlab.com/YOUR_USERNAME/multi-agent-research-system.git

# 推送代码
git push -u origin main
```

---

## 🔧 Git配置（首次使用）

### 配置用户信息

```bash
# 设置用户名和邮箱
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 配置SSH密钥（推荐）

#### 1. 生成SSH密钥

```bash
# 生成密钥（使用您的邮箱）
ssh-keygen -t ed25519 -C "your.email@example.com"

# 查看公钥
cat ~/.ssh/id_ed25519.pub
```

#### 2. 添加到GitHub/GitLab

- GitHub: Settings → SSH and GPG keys → New SSH key
- GitLab: Preferences → SSH Keys

#### 3. 测试连接

```bash
# GitHub
ssh -T git@github.com

# GitLab
ssh -T git@gitlab.com
```

---

## 📋 推送检查清单

- [ ] Git已安装并配置用户信息
- [ ] 已在GitHub/GitLab创建仓库
- [ ] 远程仓库地址已添加
- [ ] SSH密钥已配置（如使用SSH）
- [ ] 代码已成功推送

---

## 🔍 常见问题

### 问题1：远程仓库已存在

**错误**：
```
remote origin already exists
```

**解决**：
```bash
# 移除旧的远程仓库
git remote remove origin

# 添加新的远程仓库
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
```

### 问题2：推送被拒绝

**错误**：
```
! [rejected] main -> main (fetch first)
```

**解决**：
```bash
# 方案1：拉取并合并（如果远程仓库有内容）
git pull origin main --allow-unrelated-histories
git push -u origin main

# 方案2：强制推送（⚠️ 会覆盖远程内容）
git push -u origin main --force
```

### 问题3：认证失败

**错误**：
```
Authentication failed
```

**解决**：
```bash
# 方案1：使用个人访问令牌（GitHub）
# 1. 访问 GitHub → Settings → Developer settings → Personal access tokens
# 2. 生成新token
# 3. 推送时使用token作为密码

# 方案2：使用SSH
git remote set-url origin git@github.com:YOUR_USERNAME/YOUR_REPO.git
```

### 问题4：大文件无法推送

**错误**：
```
File larger than 100MB
```

**解决**：
```bash
# 安装Git LFS
git lfs install

# 追踪大文件
git lfs track "*.mp4"
git lfs track "*.pdf"

# 重新提交
git add .gitattributes
git commit -m "chore: add git lfs config"
git push
```

---

## 🎯 推送后的操作

### 添加仓库描述

访问仓库Settings → General → Description

### 设置主页

Settings → General → GitHub Pages → main分支

### 添加Topics标签

在仓库主页添加标签：
- `multi-agent`
- `langgraph`
- `langchain`
- `research-system`
- `ai-agent`
- `python`

### 创建Release

1. 点击 "Releases" → "Create a new release"
2. 填写版本号：`v1.0.0`
3. 填写更新说明
4. 发布

---

## 📊 当前项目统计

```
提交次数：5次
分支：main
远程仓库：未配置
待推送：所有提交
```

---

## 🆘 需要帮助？

提供以下信息，我可以帮您推送：
1. 您的GitHub/GitLab用户名
2. 仓库名称（如果已创建）
3. 使用HTTPS还是SSH

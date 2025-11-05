# 环境配置指南

## 🔐 安全的Token管理

本项目使用 `.env` 文件来管理敏感的API Token，而不是在代码中硬编码。这是更安全的做法。

## 📋 步骤1：安装依赖

首先安装项目所需的Python依赖：

```bash
pip install -r requirements.txt
```

关键依赖：
- `tushare` - Tushare Pro API
- `pandas` - 数据处理
- `python-dotenv` - .env文件支持

## 🔑 步骤2：配置Token

### 方式A：从模板创建（推荐）

```bash
# 进入项目目录
cd hot_stocks_analysis

# 复制 .env.example 为 .env
cp .env.example .env

# 使用编辑器打开 .env 并填入你的实际token
# Mac/Linux:
nano .env

# Windows:
notepad .env
```

### 方式B：直接编辑

直接编辑项目中的 `.env` 文件：

```
TUSHARE_TOKEN=your_actual_token_here
```

替换 `your_actual_token_here` 为你的实际token值。

## ✅ 验证配置

运行任意脚本来验证配置是否正确：

```bash
python scripts/get_hot_stocks_all.py
```

如果输出中包含 `✓ 数据获取完成！`，说明配置成功。

如果出现错误信息 `❌ 错误：未找到 TUSHARE_TOKEN`，说明：
- `.env` 文件不存在
- `.env` 文件中没有 `TUSHARE_TOKEN` 变量
- Token值为空

## 📁 文件说明

```
.env.example    ← 配置模板，包含所有可配置项和说明
.env            ← 实际配置文件（包含你的token）
                  ⚠️  不要提交到git，已在.gitignore中
```

## 🔒 安全提示

### ⚠️ 重要！

1. **永远不要提交 `.env` 文件到Git**
   - `.env` 文件已添加到 `.gitignore`
   - 如果你不小心提交了，请立即更新token

2. **妥善保管你的Token**
   - 不要分享给任何人
   - 不要在代码中硬编码
   - 如果泄露，立即更新

3. **使用环境变量而不是硬编码**
   - 所有脚本都已改为从 `.env` 读取
   - 永远不要在代码中出现实际的token值

## 🔄 .env文件内容示例

```ini
# Tushare API Configuration
# 复制本文件为 .env，并填入你的实际token值

# Tushare Pro API Token
TUSHARE_TOKEN=2876ea85cb005fb5fa17c809a98174f2d5aae8b1f830110a5ead6211
```

## 📝 常见问题

### Q: 如何获取Tushare Token？

A: 访问 https://tushare.pro，注册账户后在个人中心获取。

### Q: 可以在多台电脑上使用吗？

A: 可以。在每台电脑上：
1. 克隆项目
2. 复制 `.env.example` 为 `.env`
3. 填入相同的token

### Q: .env文件被删除了怎么办？

A: 不用担心，再按照上面的步骤重新创建即可。

### Q: 如何验证token是否有效？

A: 运行任意脚本，如果能成功获取数据说明token有效。

### Q: 可以使用不同的Token吗？

A: 可以。在 `.env` 文件中修改 `TUSHARE_TOKEN` 的值即可。

## 🚀 现在你可以开始使用了！

```bash
# 获取双源热榜数据
python scripts/get_hot_stocks_all.py

# 分析数据差异
python scripts/analyze_hot_stocks.py

# 生成综合报告
python scripts/generate_report.py
```

---

**最后更新**：2025-11-05

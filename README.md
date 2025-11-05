# 热榜股票代码获取工具

一套完整的Python工具集，用于获取和分析同花顺和东方财富的热榜股票数据。

## 📚 项目概述

本项目提供以下功能：
- 📊 获取同花顺App热榜数据（前100名）
- 📈 获取东方财富App热榜数据（前100名）
- 🔀 双源数据对比和交集分析
- 💾 支持多格式输出（CSV、TXT、JSON）
- 🎯 自动去重和数据清洗

## 📁 文件结构

### 核心脚本

| 脚本文件 | 功能描述 | 推荐指数 |
|---------|---------|---------|
| `get_hot_stocks_all.py` | **双源版本**（同花顺+东方财富）| ⭐⭐⭐⭐⭐ |
| `analyze_hot_stocks.py` | 热榜数据对比分析工具 | ⭐⭐⭐⭐⭐ |
| `get_ths_hot_advanced.py` | 单源版本（仅同花顺） | ⭐⭐⭐⭐ |
| `get_ths_hot.py` | 基础版本（仅同花顺） | ⭐⭐⭐ |

### 输出文件示例

**单日数据（以20251104为例）：**

```
ths_hot_20251104.csv                    # 同花顺详细数据
dc_hot_20251104.csv                     # 东方财富详细数据
ths_stock_codes_20251104.txt            # 同花顺股票代码列表
ths_stock_codes_20251104.json           # 同花顺JSON格式
dc_stock_codes_20251104.txt             # 东方财富股票代码列表
dc_stock_codes_20251104.json            # 东方财富JSON格式
merged_stock_codes_20251104.txt         # 合并后的所有代码
merged_stock_codes_20251104.json        # 合并后JSON格式
hot_stocks_analysis_20251104.json       # 对比分析结果
```

## 🚀 快速开始

### 前置准备

```bash
# 安装依赖
pip install tushare pandas
```

### 基本使用

#### 1. 获取双源热榜数据（推荐）

```bash
python get_hot_stocks_all.py
```

输出：
- 同花顺热榜数据（103只股票）
- 东方财富热榜数据（174只股票）
- 交集数据（98只）
- 合并数据（179只）

#### 2. 分析两个平台的差异

```bash
python analyze_hot_stocks.py
```

输出：
- 两个平台都出现的股票
- 仅在同花顺出现的股票
- 仅在东方财富出现的股票
- 详细对比表格

#### 3. 仅获取同花顺数据（高级版）

```bash
python get_ths_hot_advanced.py
```

#### 4. 仅获取同花顺数据（基础版）

```bash
python get_ths_hot.py
```

## 📊 API 接口说明

### 同花顺热榜接口 - `ths_hot()`

**参数：**
- `trade_date` (str): 交易日期，格式 YYYYMMDD
- `market` (str): 热榜类型
- `fields` (str): 返回字段列表

**market 可选值：**
- `热股` - 个股热榜（默认）
- `ETF` - ETF基金热榜
- `可转债` - 可转债热榜
- `行业板块` - 行业板块热榜
- `概念板块` - 概念板块热榜
- `期货` - 期货热榜
- `港股` - 港股热榜
- `热基` - 热门基金
- `美股` - 美股热榜

**返回字段：**
```
trade_date     - 交易日期
ts_code        - 股票代码 (格式: 代码.交易所)
ts_name        - 股票名称
rank           - 排名
pct_change     - 涨跌幅 (%)
current_price  - 当前价格
hot            - 热度值
concept        - 标签/概念 (JSON格式)
```

### 东方财富热榜接口 - `dc_hot()`

**参数：**
- `trade_date` (str): 交易日期，格式 YYYYMMDD
- `market` (str): 热榜类型
- `hot_type` (str): 热点类型

**market 可选值：**
- `A股市场` - A股热榜（默认）
- `ETF基金` - ETF基金热榜
- `港股市场` - 港股热榜
- `美股市场` - 美股热榜

**hot_type 可选值：**
- `人气榜` - 人气热榜（默认）
- `飙升榜` - 飙升热榜

**返回字段：**
```
trade_date     - 交易日期
ts_code        - 股票代码
ts_name        - 股票名称
rank           - 排名
pct_change     - 涨跌幅 (%)
current_price  - 当前价格
rank_time      - 排行榜获取时间
```

## 📈 数据对比示例

### 同花顺热榜 TOP 10

| 排名 | 代码 | 名称 | 涨跌幅 | 热度值 |
|------|------|------|--------|--------|
| 1 | 000592.SZ | 平潭发展 | +10.01% | 1,093,308 |
| 2 | 601929.SH | 吉视传媒 | +10.07% | 695,475 |
| 3 | 603686.SH | 福龙马 | +9.99% | 635,167 |
| 4 | 002639.SZ | 雪人集团 | +9.98% | 551,162 |
| 5 | 000555.SZ | 神州信息 | +5.04% | 460,764 |

### 东方财富热榜 TOP 10

| 排名 | 代码 | 名称 | 涨跌幅 | 排名时间 |
|------|------|------|--------|---------|
| 1 | 000592.SZ | 平潭发展 | +10.01% | 10:00:00 |
| 2 | 600089.SH | 特变电工 | +10.01% | 10:00:00 |
| 2 | 603686.SH | 福龙马 | +9.99% | 10:00:00 |
| 2 | 000777.SZ | 中核科技 | +10.02% | 10:00:00 |
| 3 | 600667.SH | 太极实业 | +10.03% | 10:00:00 |

### 交集统计（2025-11-04）

```
同花顺热榜：103 只股票
东方财富热榜：174 只股票
两个平台都出现：98 只股票（交集）
仅在同花顺：5 只股票
仅在东方财富：76 只股票
合并后（去重）：179 只股票
```

## 💡 使用示例

### 在Python代码中调用

```python
import tushare as ts

# 初始化API
TOKEN = 'your_token_here'
pro = ts.pro_api(TOKEN)

# 获取同花顺热榜
ths_df = pro.ths_hot(
    trade_date='20251104',
    market='热股',
    fields='ts_code,ts_name,rank,pct_change,hot'
)

# 获取东方财富热榜
dc_df = pro.dc_hot(
    trade_date='20251104',
    market='A股市场',
    hot_type='人气榜',
    fields='ts_code,ts_name,rank,pct_change'
)

print(ths_df)
print(dc_df)
```

### 指定自定义日期

```python
# 编辑脚本中的日期参数
df = get_ths_hot_data(trade_date='20251101', market='热股')
df = get_dc_hot_data(trade_date='20251101', market='A股市场')
```

### 获取其他热榜类型

```python
# 同花顺ETF热榜
pro.ths_hot(trade_date='20251104', market='ETF')

# 东方财富港股热榜
pro.dc_hot(trade_date='20251104', market='港股市场')

# 东方财富飙升榜
pro.dc_hot(trade_date='20251104', market='A股市场', hot_type='飙升榜')
```

## 📝 数据说明

### 股票代码格式

- `.SZ` - 深圳交易所（主板、中小板、创业板）
- `.SH` - 上海交易所（主板、科创板）

### 更新频率

- **同花顺热榜**：每日盘中提取4次，收盘后4次，最晚22点提取一次
- **东方财富热榜**：每日盘中提取4次，收盘后4次，最晚22点提取一次

### 数据版权

本工具获取的数据来自 TuShare Pro（同花顺数据）：
- **个人使用**：自由使用
- **商业使用**：请主动联系同花顺获取授权

## 🔧 技术栈

- **数据源**：TuShare Pro API
- **编程语言**：Python 3.6+
- **主要库**：pandas, requests, tushare

## ❓ 常见问题

### Q1: 如何配置Token？

脚本已包含Token，直接运行即可。如需更改Token，编辑脚本中的：
```python
TOKEN = 'your_token_here'
```

### Q2: 获取数据失败怎么办？

1. 检查Token是否有效且未过期
2. 检查网络连接
3. 确认指定日期是交易日
4. 检查账户是否有足够的积分

### Q3: 如何处理缺失数据？

脚本会自动：
- 跳过周末和节假日
- 向前查找最近的有数据的交易日（最多15天）
- 去除重复记录

### Q4: CSV文件太大怎么办？

可以在脚本中修改保存逻辑，仅保存部分字段：
```python
df = df[['ts_code', 'ts_name', 'rank', 'pct_change']]
df.to_csv('output.csv', index=False)
```

### Q5: 如何批量获取多日期数据？

可以修改脚本，添加日期循环：
```python
for i in range(10):
    date = (datetime.now() - timedelta(days=i)).strftime('%Y%m%d')
    df = pro.ths_hot(trade_date=date)
```

## 📚 参考资源

- [TuShare官网](https://tushare.pro)
- [TuShare文档](https://tushare.pro/document/2)
- [同花顺热榜接口](https://tushare.pro/document/2_doc_id=320)
- [东方财富热榜接口](https://tushare.pro/document/2_doc_id=321)

## 📊 更新日志

### v2.0 (2025-11-05)
- ✨ 新增东方财富热榜支持
- ✨ 新增双源数据对比功能
- ✨ 新增交集分析工具
- ✨ 支持多热榜类型（人气榜、飙升榜）
- 🔧 优化数据输出格式
- 📈 改进数据统计和展示

### v1.0 (2025-11-05)
- ✓ 初始版本（同花顺热榜）
- ✓ 自动交易日查找
- ✓ 多格式输出（CSV、TXT、JSON）
- ✓ 自动去重功能

## 📄 License

本项目为学习和研究用途，遵循TuShare使用协议。

---

**最后更新**：2025-11-05

**推荐使用脚本**：`get_hot_stocks_all.py` + `analyze_hot_stocks.py`

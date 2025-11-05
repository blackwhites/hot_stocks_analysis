# 热榜股票工具使用指南

## 🎯 快速开始

### 三行命令，获取完整数据分析

```bash
python get_hot_stocks_all.py      # 获取两个平台的热榜数据
python analyze_hot_stocks.py       # 分析两个平台的差异
python generate_report.py          # 生成综合报告
```

## 📊 工具清单

### 1. 主工具：双源热榜获取 ⭐⭐⭐⭐⭐

**脚本**：`get_hot_stocks_all.py`

**功能**：
- 同时获取同花顺和东方财富的热榜数据
- 自动去重和数据清洗
- 生成对比表格
- 支持多种输出格式

**使用**：
```bash
python get_hot_stocks_all.py
```

**输出文件**：
```
ths_hot_20251104.csv              # 同花顺详细数据
dc_hot_20251104.csv               # 东方财富详细数据
ths_stock_codes_20251104.txt      # 同花顺代码列表
dc_stock_codes_20251104.txt       # 东方财富代码列表
merged_stock_codes_20251104.txt   # 合并代码列表（179只）
```

---

### 2. 分析工具：交集对比分析 ⭐⭐⭐⭐⭐

**脚本**：`analyze_hot_stocks.py`

**功能**：
- 分析两个平台的交集股票
- 统计独特的股票
- 生成详细的对比表格
- 保存分析结果为JSON

**使用**：
```bash
python analyze_hot_stocks.py
```

**输出**：
```
两个平台都出现的股票：98 只
仅在同花顺出现的股票：5 只
仅在东方财富出现的股票：76 只
合并后（去重）：179 只股票
```

---

### 3. 报告工具：综合报告生成 ⭐⭐⭐⭐⭐

**脚本**：`generate_report.py`

**功能**：
- 生成纯文本格式报告
- 生成Markdown格式报告
- 包含TOP排行、统计、对比
- 适合直接分享和发布

**使用**：
```bash
python generate_report.py
```

**输出文件**：
```
hot_stocks_report_20251104.txt    # 文本格式报告
hot_stocks_report_20251104.md     # Markdown格式报告
```

---

### 4. 增强版：仅同花顺热榜 ⭐⭐⭐⭐

**脚本**：`get_ths_hot_advanced.py`

**功能**：
- 仅获取同花顺热榜数据
- 自动去重
- 支持多格式输出

**使用**：
```bash
python get_ths_hot_advanced.py
```

---

### 5. 基础版：仅同花顺热榜 ⭐⭐⭐

**脚本**：`get_ths_hot.py`

**功能**：
- 基础版本，功能简洁
- 自动查找最近交易日
- CSV输出

**使用**：
```bash
python get_ths_hot.py
```

---

## 📈 数据统计对比（2025-11-04）

| 指标 | 同花顺 | 东方财富 | 合并 |
|------|--------|---------|------|
| **总股票数** | 103 | 174 | 179 |
| **交集** | 98 (95.1%) | 98 (56.3%) | - |
| **独有** | 5 | 76 | - |

### 排名第1的股票

**同花顺**：000592.SZ（平潭发展，涨幅10.01%，热度113万）
**东方财富**：000592.SZ（平潭发展，涨幅10.01%）

*两个平台第1名的股票相同！*

---

## 💡 实用示例

### 示例1：获取今日热榜代码

```bash
python get_hot_stocks_all.py
# 输出文件：merged_stock_codes_YYYYMMDD.txt
```

### 示例2：对比两个平台

```bash
python analyze_hot_stocks.py
# 查看：
# - 两个平台都看好的股票
# - 平台特有的选择
# - 排名差异分析
```

### 示例3：生成报告文档

```bash
python generate_report.py
# 生成markdown报告，可直接发布到Notion、GitHub等
```

### 示例4：批量处理多日期

编辑脚本，修改日期循环：
```python
from datetime import datetime, timedelta

for i in range(5):
    date = (datetime.now() - timedelta(days=i)).strftime('%Y%m%d')
    df = pro.ths_hot(trade_date=date)
    # 处理数据...
```

---

## 📊 输出文件说明

### CSV格式文件

**ths_hot_YYYYMMDD.csv** - 同花顺热榜详细数据
```
列名: trade_date, ts_code, ts_name, rank, pct_change, current_price, hot, concept
行数: 100左右（去重后）
```

**dc_hot_YYYYMMDD.csv** - 东方财富热榜详细数据
```
列名: trade_date, ts_code, ts_name, rank, pct_change, current_price, rank_time
行数: 150-200左右（去重后）
```

### TXT格式文件（股票代码）

每行一个代码，可直接导入其他工具：
```
000592.SZ
601929.SH
603686.SH
...
```

### JSON格式文件

结构化数据，便于程序处理：
```json
{
  "source": "同花顺",
  "count": 103,
  "stock_codes": ["000592.SZ", "601929.SH", ...]
}
```

---

## 🔍 数据说明

### 热度值 (hot)
- 同花顺独有
- 数值越大，热度越高
- 范围：几千到100万+

### 排名 (rank)
- 两个平台都有
- 数值越小，排名越靠前
- 1是第1名

### 涨跌幅 (pct_change)
- 当日股票涨跌百分比
- 正数表示上涨
- 负数表示下跌

---

## ❓ 常见问题

**Q: 为什么两个平台的数据数量不同？**
A: 因为排序算法不同。同花顺主要看热度，东方财富综合考虑人气、涨幅等多个因素。

**Q: 如何获取历史数据？**
A: 修改脚本中的trade_date参数，或添加日期循环遍历。

**Q: 数据更新的频率？**
A: 每日盘中和盘后多次更新，最晚22点获取一次。

**Q: 可以用于量化投资吗？**
A: 可以作为参考，但不应作为唯一决策依据。

---

## 🛠 技术细节

### API限制
- 单次请求最多返回100-300条记录
- 脚本已处理去重和分页

### 数据质量
- 自动跳过周末和假期
- 数据来自官方API，准确可靠
- 如遇异常，脚本会自动降级处理

### 性能
- 单次获取时间：1-5秒
- 内存占用：<50MB
- 网络要求：≥1Mbps

---

## 📚 相关资源

- [TuShare官网](https://tushare.pro)
- [同花顺热榜API](https://tushare.pro/document/2_doc_id=320)
- [东方财富热榜API](https://tushare.pro/document/2_doc_id=321)

---

## 📝 更新记录

**v2.0（2025-11-05）**
- ✨ 支持东方财富热榜
- ✨ 双源数据对比
- ✨ 交集分析工具
- ✨ 综合报告生成

---

## 🎓 最佳实践

### 每日使用流程
```bash
# 1. 获取最新数据
python get_hot_stocks_all.py

# 2. 分析数据差异
python analyze_hot_stocks.py

# 3. 生成分享报告
python generate_report.py

# 4. 查看merged_stock_codes_*.txt，导入你的投资系统
```

### 周报使用
```bash
# 收集7日数据后，进行周度对比分析
# 观察热榜中的常客和新晋明星股
```

### 研究使用
```bash
# 导出CSV到Excel/Python/R进行深度分析
# 结合技术面、基本面进行多维度研究
```

---

## 📞 反馈和改进

如有问题或建议，欢迎提出！

---

**最后更新**：2025-11-05
**推荐工具组合**：`get_hot_stocks_all.py` + `analyze_hot_stocks.py` + `generate_report.py`

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
热榜数据综合报告生成工具
生成包含对比、分析、统计的完整报告
"""

import pandas as pd
from datetime import datetime
import json


def generate_text_report(ths_df, dc_df, date_str='20251104'):
    """
    生成纯文本格式的综合报告
    """
    ths_codes = set(ths_df['ts_code'].unique())
    dc_codes = set(dc_df['ts_code'].unique())
    intersection = ths_codes & dc_codes

    report = []
    report.append("=" * 100)
    report.append("热榜股票数据综合报告")
    report.append("=" * 100)
    report.append("")
    report.append(f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"数据日期：{date_str}")
    report.append("")

    # 数据概览
    report.append("【数据概览】")
    report.append("-" * 100)
    report.append(f"同花顺热榜股票数量：{len(ths_codes)} 只")
    report.append(f"东方财富热榜股票数量：{len(dc_codes)} 只")
    report.append(f"两个平台交集：{len(intersection)} 只 ({100*len(intersection)/len(ths_codes):.1f}%)")
    report.append(f"合并后股票数量：{len(ths_codes | dc_codes)} 只")
    report.append("")

    # 同花顺排行榜
    report.append("【同花顺热榜 TOP 20】")
    report.append("-" * 100)
    report.append(f"{'排名':<6} {'代码':<12} {'名称':<12} {'涨跌幅(%)':<12} {'价格':<12}")
    report.append("-" * 100)

    for idx, row in ths_df.head(20).iterrows():
        report.append(f"{int(row['rank']):<6} {row['ts_code']:<12} {str(row['ts_name']):<12} "
                     f"{float(row['pct_change']):<12.2f} {float(row['current_price']):<12.2f}")

    report.append("")

    # 东方财富排行榜
    report.append("【东方财富热榜 TOP 20】")
    report.append("-" * 100)
    report.append(f"{'排名':<6} {'代码':<12} {'名称':<12} {'涨跌幅(%)':<12} {'价格':<12}")
    report.append("-" * 100)

    for idx, row in dc_df.head(20).iterrows():
        report.append(f"{int(row['rank']):<6} {row['ts_code']:<12} {str(row['ts_name']):<12} "
                     f"{float(row['pct_change']):<12.2f} {float(row['current_price']):<12.2f}")

    report.append("")

    # 两个平台都出现的股票
    report.append("【两个平台都出现的股票 TOP 20】")
    report.append("-" * 100)
    report.append(f"{'代码':<12} {'名称':<12} {'同花顺排名':<12} {'东方财富排名':<12} {'涨跌幅(%)':<12}")
    report.append("-" * 100)

    ths_dict = {row['ts_code']: row for _, row in ths_df.iterrows()}
    dc_dict = {row['ts_code']: row for _, row in dc_df.iterrows()}

    intersection_list = sorted(list(intersection))
    for code in intersection_list[:20]:
        ths_row = ths_dict.get(code, {})
        dc_row = dc_dict.get(code, {})
        name = ths_row.get('ts_name', '')
        ths_rank = ths_row.get('rank', '-')
        dc_rank = dc_row.get('rank', '-')
        pct_change = ths_row.get('pct_change', 0)

        report.append(f"{code:<12} {str(name):<12} {str(ths_rank):<12} {str(dc_rank):<12} {float(pct_change):<12.2f}")

    report.append("")
    report.append("=" * 100)

    return '\n'.join(report)


def generate_markdown_report(ths_df, dc_df, date_str='20251104'):
    """
    生成Markdown格式的综合报告
    """
    ths_codes = set(ths_df['ts_code'].unique())
    dc_codes = set(dc_df['ts_code'].unique())
    intersection = ths_codes & dc_codes

    report = []
    report.append("# 热榜股票数据综合报告")
    report.append("")
    report.append(f"**生成时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"**数据日期**：{date_str}")
    report.append("")

    # 数据概览
    report.append("## 数据概览")
    report.append("")
    report.append(f"| 指标 | 数值 |")
    report.append(f"|------|------|")
    report.append(f"| 同花顺热榜 | {len(ths_codes)} 只 |")
    report.append(f"| 东方财富热榜 | {len(dc_codes)} 只 |")
    report.append(f"| 交集数量 | {len(intersection)} 只 ({100*len(intersection)/len(ths_codes):.1f}%) |")
    report.append(f"| 合并总数 | {len(ths_codes | dc_codes)} 只 |")
    report.append("")

    # 同花顺排行榜
    report.append("## 同花顺热榜 TOP 15")
    report.append("")
    report.append("| 排名 | 代码 | 名称 | 涨跌幅(%) | 价格 |")
    report.append("|------|------|------|----------|------|")

    for idx, row in ths_df.head(15).iterrows():
        report.append(f"| {int(row['rank'])} | {row['ts_code']} | {row['ts_name']} | "
                     f"{float(row['pct_change']):.2f}% | {float(row['current_price']):.2f} |")

    report.append("")

    # 东方财富排行榜
    report.append("## 东方财富热榜 TOP 15")
    report.append("")
    report.append("| 排名 | 代码 | 名称 | 涨跌幅(%) | 价格 |")
    report.append("|------|------|------|----------|------|")

    for idx, row in dc_df.head(15).iterrows():
        report.append(f"| {int(row['rank'])} | {row['ts_code']} | {row['ts_name']} | "
                     f"{float(row['pct_change']):.2f}% | {float(row['current_price']):.2f} |")

    report.append("")

    # 两个平台都出现的股票
    report.append("## 交集股票 TOP 15")
    report.append("")
    report.append("| 代码 | 名称 | 同花顺排名 | 东方财富排名 | 涨跌幅(%) |")
    report.append("|------|------|-----------|-----------|----------|")

    ths_dict = {row['ts_code']: row for _, row in ths_df.iterrows()}
    dc_dict = {row['ts_code']: row for _, row in dc_df.iterrows()}

    intersection_list = sorted(list(intersection))
    for code in intersection_list[:15]:
        ths_row = ths_dict.get(code, {})
        dc_row = dc_dict.get(code, {})
        name = ths_row.get('ts_name', '')
        ths_rank = ths_row.get('rank', '-')
        dc_rank = dc_row.get('rank', '-')
        pct_change = ths_row.get('pct_change', 0)

        report.append(f"| {code} | {name} | {ths_rank} | {dc_rank} | {float(pct_change):.2f}% |")

    report.append("")
    report.append("---")
    report.append("*本报告由热榜数据综合报告生成工具自动生成*")

    return '\n'.join(report)


def save_report(content, filename, format_type='text'):
    """
    保存报告到文件
    """
    import os
    os.makedirs('hot_stocks_analysis/data', exist_ok=True)

    try:
        filepath = f'hot_stocks_analysis/data/{filename}'
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ {format_type.upper()}格式报告已保存到 {filepath}")
    except Exception as e:
        print(f"✗ 保存报告失败：{e}")


def main():
    """主函数"""
    date_str = '20251104'

    # 加载数据
    print("加载数据...")
    try:
        ths_df = pd.read_csv(f'hot_stocks_analysis/data/hot_stocks_tonghuashun_{date_str}.csv')
        dc_df = pd.read_csv(f'hot_stocks_analysis/data/hot_stocks_eastmoney_{date_str}.csv')
    except:
        print("✗ 无法加载数据文件")
        return

    # 生成文本报告
    print("\n生成报告...\n")
    text_report = generate_text_report(ths_df, dc_df, date_str)
    markdown_report = generate_markdown_report(ths_df, dc_df, date_str)

    # 保存报告
    save_report(text_report, f'report_summary_{date_str}.txt', 'text')
    save_report(markdown_report, f'report_summary_{date_str}.md', 'markdown')

    # 打印预览
    print("\n" + "=" * 100)
    print("报告预览（前30行）")
    print("=" * 100 + "\n")
    lines = text_report.split('\n')
    for line in lines[:30]:
        print(line)
    print(f"\n... (共 {len(lines)} 行)\n")

    print("✓ 报告生成完成！\n")


if __name__ == '__main__':
    main()

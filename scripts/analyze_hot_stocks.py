#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
热榜数据分析工具 - 分析同花顺和东方财富的交集和差异
"""

import pandas as pd
from datetime import datetime
import json


def load_csv_data(filename):
    """加载CSV数据"""
    try:
        return pd.read_csv(filename)
    except:
        return None


def analyze_intersection(ths_df, dc_df):
    """
    分析两个热榜的交集
    返回既在同花顺也在东方财富的股票
    """
    ths_codes = set(ths_df['ts_code'].unique())
    dc_codes = set(dc_df['ts_code'].unique())

    intersection = ths_codes & dc_codes
    ths_only = ths_codes - dc_codes
    dc_only = dc_codes - ths_codes

    return intersection, ths_only, dc_only


def print_analysis(ths_df, dc_df, date_str='20251104'):
    """
    打印分析结果
    """
    print("\n" + "=" * 100)
    print("热榜数据交集分析")
    print("=" * 100 + "\n")

    intersection, ths_only, dc_only = analyze_intersection(ths_df, dc_df)

    print(f"数据日期：{date_str}\n")
    print(f"同花顺热榜：{len(set(ths_df['ts_code'].unique()))} 只股票")
    print(f"东方财富热榜：{len(set(dc_df['ts_code'].unique()))} 只股票")
    print(f"\n两个平台都出现的股票：{len(intersection)} 只")
    print(f"仅在同花顺的股票：{len(ths_only)} 只")
    print(f"仅在东方财富的股票：{len(dc_only)} 只")
    print(f"合并后（去重）：{len(set(ths_df['ts_code'].unique()) | set(dc_df['ts_code'].unique()))} 只\n")

    # 显示两个平台都出现的股票
    print("=" * 100)
    print("两个平台都出现的股票（共 {} 只）".format(len(intersection)))
    print("=" * 100)

    # 获取交集股票的详细信息
    intersection_list = list(intersection)
    intersection_list.sort()

    ths_dict = {row['ts_code']: row for _, row in ths_df.iterrows()}
    dc_dict = {row['ts_code']: row for _, row in dc_df.iterrows()}

    print(f"{'股票代码':<12} {'股票名称':<12} {'同花顺排名':<12} {'东方财富排名':<12} {'涨跌幅(%)':<12}")
    print("-" * 100)

    for code in intersection_list[:50]:  # 显示前50个
        ths_row = ths_dict.get(code, {})
        dc_row = dc_dict.get(code, {})

        name = ths_row.get('ts_name', dc_row.get('ts_name', ''))
        ths_rank = ths_row.get('rank', '-')
        dc_rank = dc_row.get('rank', '-')
        pct_change = ths_row.get('pct_change', dc_row.get('pct_change', 0))

        print(f"{code:<12} {str(name):<12} {str(ths_rank):<12} {str(dc_rank):<12} {float(pct_change):<12.2f}")

    # 显示仅在同花顺的股票
    print("\n" + "=" * 100)
    print("仅在同花顺出现的股票（共 {} 只）".format(len(ths_only)))
    print("=" * 100)

    ths_only_list = sorted(list(ths_only))
    print(f"{'代码':<12} {'名称':<12} {'排名':<8} {'涨跌幅(%)':<12} {'当前价':<12}")
    print("-" * 100)

    for code in ths_only_list[:30]:
        row = ths_dict.get(code, {})
        name = row.get('ts_name', '')
        rank = row.get('rank', '-')
        pct_change = row.get('pct_change', 0)
        price = row.get('current_price', 0)

        print(f"{code:<12} {str(name):<12} {str(rank):<8} {float(pct_change):<12.2f} {float(price):<12.2f}")

    # 显示仅在东方财富的股票
    print("\n" + "=" * 100)
    print("仅在东方财富出现的股票（共 {} 只）".format(len(dc_only)))
    print("=" * 100)

    dc_only_list = sorted(list(dc_only))
    print(f"{'代码':<12} {'名称':<12} {'排名':<8} {'涨跌幅(%)':<12} {'当前价':<12}")
    print("-" * 100)

    for code in dc_only_list[:30]:
        row = dc_dict.get(code, {})
        name = row.get('ts_name', '')
        rank = row.get('rank', '-')
        pct_change = row.get('pct_change', 0)
        price = row.get('current_price', 0)

        print(f"{code:<12} {str(name):<12} {str(rank):<8} {float(pct_change):<12.2f} {float(price):<12.2f}")

    print("\n" + "=" * 100 + "\n")

    return {
        'intersection': sorted(list(intersection)),
        'ths_only': sorted(list(ths_only)),
        'dc_only': sorted(list(dc_only))
    }


def save_analysis(analysis_data, date_str='20251104'):
    """
    保存分析结果到JSON
    """
    import os
    os.makedirs('hot_stocks_analysis/data', exist_ok=True)

    try:
        filename = f'hot_stocks_analysis/data/analysis_intersection_{date_str}.json'
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump({
                'date': date_str,
                'intersection_count': len(analysis_data['intersection']),
                'ths_only_count': len(analysis_data['ths_only']),
                'dc_only_count': len(analysis_data['dc_only']),
                'intersection': analysis_data['intersection'],
                'ths_only': analysis_data['ths_only'],
                'dc_only': analysis_data['dc_only']
            }, f, ensure_ascii=False, indent=2)
        print(f"✓ 分析结果已保存到 {filename}\n")
    except Exception as e:
        print(f"✗ 保存失败：{e}\n")


def main():
    """主函数"""
    date_str = '20251104'

    # 加载数据
    print("加载数据...")
    ths_df = load_csv_data(f'hot_stocks_analysis/data/hot_stocks_tonghuashun_{date_str}.csv')
    dc_df = load_csv_data(f'hot_stocks_analysis/data/hot_stocks_eastmoney_{date_str}.csv')

    if ths_df is None or dc_df is None:
        print("✗ 无法加载数据文件，请确保 CSV 文件存在")
        return

    # 分析数据
    analysis_data = print_analysis(ths_df, dc_df, date_str)

    # 保存分析结果
    save_analysis(analysis_data, date_str)


if __name__ == '__main__':
    main()

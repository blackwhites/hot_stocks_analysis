#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
获取同花顺热榜前100名当天股票代码（增强版）
支持去重、导出多种格式、自定义热榜类型等功能
"""

import tushare as ts
from datetime import datetime, timedelta
import pandas as pd
import json
import os
from dotenv import load_dotenv

# 加载 .env 文件
env_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(env_path)

# 从环境变量读取 token
TOKEN = os.getenv('TUSHARE_TOKEN')
if not TOKEN:
    raise ValueError("❌ 错误：未找到 TUSHARE_TOKEN，请确保 .env 文件存在且包含有效的 token")

# 初始化 Pro API
pro = ts.pro_api(TOKEN)


def get_ths_hot_top100(trade_date=None, market='热股'):
    """
    获取同花顺热榜前100名股票数据

    参数：
        trade_date (str): 交易日期，格式为 'YYYYMMDD'，如不指定则为今日
        market (str): 热榜类型，默认为 '热股'

    返回：
        DataFrame: 包含热榜数据的数据框
    """

    if trade_date is None:
        trade_date = datetime.now().strftime('%Y%m%d')

    try:
        print(f"正在获取 {trade_date} 的同花顺{market}热榜数据...")

        df = pro.ths_hot(
            trade_date=trade_date,
            market=market,
            fields='trade_date,ts_code,ts_name,rank,pct_change,current_price,hot,concept'
        )

        if df is None or len(df) == 0:
            return None

        # 按排行排序并取前100条
        df = df.sort_values('rank')
        df_top100 = df.head(100)

        print(f"共获取 {len(df_top100)} 条记录\n")
        return df_top100

    except Exception as e:
        print(f"获取数据失败：{e}")
        return None


def remove_duplicates(df):
    """
    去除重复的股票代码，保留热度值最高的记录

    参数：
        df (DataFrame): 包含热榜数据的数据框

    返回：
        DataFrame: 去重后的数据框
    """
    if df is None or len(df) == 0:
        return df

    # 按 ts_code 分组，保留每组中热度值最高的记录
    df_unique = df.loc[df.groupby('ts_code')['hot'].idxmax()]
    df_unique = df_unique.sort_values('rank')

    return df_unique


def extract_stock_codes(df, remove_dup=True):
    """
    从数据框中提取股票代码

    参数：
        df (DataFrame): 包含热榜数据的数据框
        remove_dup (bool): 是否去除重复的代码

    返回：
        list: 股票代码列表
    """
    if df is None or len(df) == 0:
        return []

    if remove_dup:
        df = df.drop_duplicates(subset=['ts_code'])

    stock_codes = df['ts_code'].tolist()
    return stock_codes


def find_latest_trading_day():
    """
    查找最近的交易日（工作日）
    """
    current_date = datetime.now()

    for i in range(15):
        check_date = current_date - timedelta(days=i)
        if check_date.weekday() < 5:  # 0-4 是周一到周五
            return check_date.strftime('%Y%m%d')

    return None


def print_top_stocks(df, top_n=20):
    """
    打印前N个热股信息
    """
    if df is None or len(df) == 0:
        print("没有数据可显示")
        return

    print(f"{'排名':<6} {'股票代码':<12} {'股票名称':<12} {'涨跌幅(%)':<10} {'当前价格':<10} {'热度值':<15}")
    print("-" * 85)

    for idx, row in df.head(top_n).iterrows():
        concept_str = row.get('concept', '')[:20] if isinstance(row.get('concept'), str) else ''
        print(f"{int(row['rank']):<6} {row['ts_code']:<12} {row['ts_name']:<12} "
              f"{float(row['pct_change']):<10.2f} {float(row['current_price']):<10.2f} {float(row['hot']):<15.0f}")


def save_to_csv(df, filename='ths_hot_top100.csv'):
    """
    将数据保存到 CSV 文件
    """
    if df is None or len(df) == 0:
        print("没有数据可保存")
        return

    try:
        df.to_csv(filename, index=False, encoding='utf-8')
        print(f"✓ 数据已保存到 {filename}")
    except Exception as e:
        print(f"✗ 保存文件失败：{e}")


def save_stock_codes_txt(stock_codes, filename='stock_codes.txt'):
    """
    将股票代码保存到 TXT 文件（每行一个）
    """
    if not stock_codes:
        print("没有数据可保存")
        return

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            for code in stock_codes:
                f.write(code + '\n')
        print(f"✓ 股票代码已保存到 {filename}")
    except Exception as e:
        print(f"✗ 保存文件失败：{e}")


def save_stock_codes_json(stock_codes, filename='stock_codes.json'):
    """
    将股票代码保存到 JSON 文件
    """
    if not stock_codes:
        print("没有数据可保存")
        return

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump({'stock_codes': stock_codes, 'count': len(stock_codes)}, f, ensure_ascii=False, indent=2)
        print(f"✓ 股票代码已保存到 {filename}")
    except Exception as e:
        print(f"✗ 保存文件失败：{e}")


def main():
    """
    主函数
    """
    print("=" * 85)
    print("同花顺热榜 Top 100 股票代码获取工具")
    print("=" * 85 + "\n")

    # 自动查找最近的交易日
    trade_date = find_latest_trading_day()
    print(f"尝试获取 {trade_date} 的数据...\n")

    # 获取热榜数据
    df = get_ths_hot_top100(trade_date=trade_date)

    # 如果当前日期没有数据，往前查找
    if df is None:
        print("当前日期无数据，查找最近有数据的交易日...\n")
        current_date = datetime.now()
        for i in range(1, 15):
            check_date = current_date - timedelta(days=i)
            if check_date.weekday() < 5:
                trade_date = check_date.strftime('%Y%m%d')
                df = get_ths_hot_top100(trade_date=trade_date)
                if df is not None:
                    break

    if df is not None:
        # 去除重复
        df_unique = remove_duplicates(df)

        print("\n" + "=" * 85)
        print(f"排名前20的热股（去重后，共 {len(df_unique)} 只不重复的股票）")
        print("=" * 85 + "\n")
        print_top_stocks(df_unique, top_n=20)

        # 提取股票代码
        stock_codes = extract_stock_codes(df_unique, remove_dup=False)

        print("\n" + "=" * 85)
        print(f"前100名股票代码列表（共 {len(stock_codes)} 只股票，已去重）")
        print("=" * 85)

        # 以5个为一行打印
        for i, code in enumerate(stock_codes):
            print(f"{code:<12}", end="")
            if (i + 1) % 5 == 0:
                print()
        if len(stock_codes) % 5 != 0:
            print()

        # 保存数据
        print("\n" + "=" * 85)
        print("保存数据文件...")
        print("=" * 85 + "\n")

        save_to_csv(df_unique, f'ths_hot_{trade_date}.csv')
        save_stock_codes_txt(stock_codes, f'stock_codes_{trade_date}.txt')
        save_stock_codes_json(stock_codes, f'stock_codes_{trade_date}.json')

        print(f"\n✓ 成功获取 {len(stock_codes)} 只股票代码")
        print(f"✓ 数据日期：{trade_date}\n")

        return stock_codes
    else:
        print("✗ 无法获取数据，请检查 token 或网络连接\n")
        return None


if __name__ == '__main__':
    main()

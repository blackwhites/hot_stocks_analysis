#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
获取同花顺热榜前100名当天股票代码
使用 tushare 的 ths_hot 接口
"""

import tushare as ts
from datetime import datetime, timedelta
import pandas as pd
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
    获取同花顺热榜前100名股票代码

    参数：
        trade_date (str): 交易日期，格式为 'YYYYMMDD'，如不指定则为今日
        market (str): 热榜类型，默认为 '热股'，可选值：'热股', 'ETF', '可转债', '行业板块', '概念板块', '期货', '港股', '热基', '美股'

    返回：
        DataFrame: 包含前100名股票信息的数据框
    """

    # 如果没有指定日期，使用今日日期
    if trade_date is None:
        trade_date = datetime.now().strftime('%Y%m%d')

    try:
        # 调用 ths_hot 接口获取热榜数据
        print(f"正在获取 {trade_date} 的同花顺{market}热榜数据...")

        df = pro.ths_hot(
            trade_date=trade_date,
            market=market,
            fields='trade_date,ts_code,ts_name,rank,pct_change,current_price,hot,concept'
        )

        if df is None or len(df) == 0:
            print(f"未获取到 {trade_date} 的数据，请检查日期是否为交易日")
            return None

        # 按排行排序并取前100条
        df = df.sort_values('rank')
        df_top100 = df.head(100)

        print(f"\n共获取 {len(df_top100)} 条记录\n")

        return df_top100

    except Exception as e:
        print(f"获取数据失败：{e}")
        return None


def extract_stock_codes(df):
    """
    从数据框中提取股票代码

    参数：
        df (DataFrame): 包含热榜数据的数据框

    返回：
        list: 股票代码列表
    """
    if df is None or len(df) == 0:
        return []

    # 提取 ts_code 列并转换为列表
    stock_codes = df['ts_code'].tolist()
    return stock_codes


def print_top_stocks(df, top_n=20):
    """
    打印前N个热股信息

    参数：
        df (DataFrame): 包含热榜数据的数据框
        top_n (int): 要显示的前N条，默认20
    """
    if df is None or len(df) == 0:
        print("没有数据可显示")
        return

    print(f"{'排名':<6} {'股票代码':<12} {'股票名称':<10} {'涨跌幅(%)':<10} {'当前价格':<10} {'热度值':<15}")
    print("-" * 75)

    for idx, row in df.head(top_n).iterrows():
        print(f"{row['rank']:<6} {row['ts_code']:<12} {row['ts_name']:<10} "
              f"{row['pct_change']:<10.2f} {row['current_price']:<10.2f} {row['hot']:<15.0f}")


def save_to_csv(df, filename='ths_hot_top100.csv'):
    """
    将数据保存到 CSV 文件

    参数：
        df (DataFrame): 包含热榜数据的数据框
        filename (str): 输出文件名
    """
    if df is None or len(df) == 0:
        print("没有数据可保存")
        return

    try:
        df.to_csv(filename, index=False, encoding='utf-8')
        print(f"数据已保存到 {filename}")
    except Exception as e:
        print(f"保存文件失败：{e}")


def find_latest_trading_day():
    """
    查找最近的交易日
    """
    current_date = datetime.now()

    # 从今天开始往前查找，最多查找15天
    for i in range(15):
        check_date = current_date - timedelta(days=i)
        # 跳过周末
        if check_date.weekday() < 5:  # 0-4 是周一到周五
            return check_date.strftime('%Y%m%d')

    return None


def main():
    """
    主函数
    """
    # 自动查找最近的交易日
    trade_date = find_latest_trading_day()
    print(f"尝试获取 {trade_date} 的数据...\n")

    # 获取当日热榜前100名数据
    df = get_ths_hot_top100(trade_date=trade_date)

    # 如果当前日期没有数据，往前查找
    if df is None:
        print("尝试查找最近有数据的交易日...\n")
        current_date = datetime.now()
        for i in range(1, 15):
            check_date = current_date - timedelta(days=i)
            # 跳过周末
            if check_date.weekday() < 5:
                trade_date = check_date.strftime('%Y%m%d')
                df = get_ths_hot_top100(trade_date=trade_date)
                if df is not None:
                    break

    if df is not None:
        # 打印前20个热股信息
        print_top_stocks(df, top_n=20)

        print("\n" + "="*75)
        print("前100名股票代码列表：")
        print("="*75)

        # 提取股票代码
        stock_codes = extract_stock_codes(df)

        # 打印所有代码（每行显示5个）
        for i, code in enumerate(stock_codes):
            print(f"{code}", end="  ")
            if (i + 1) % 5 == 0:
                print()
        print("\n")

        # 保存到 CSV
        save_to_csv(df)

        print(f"\n总计: {len(stock_codes)} 只股票")

        return stock_codes

    return None


if __name__ == '__main__':
    main()

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
获取同花顺和东方财富热榜前100名股票代码（双源版）
支持同花顺热榜和东方财富热榜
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


# ==================== 同花顺热榜接口 ====================

def get_ths_hot_data(trade_date=None, market='热股'):
    """
    获取同花顺热榜数据

    参数：
        trade_date (str): 交易日期，格式为 'YYYYMMDD'
        market (str): 热榜类型，默认为 '热股'
                     可选: '热股', 'ETF', '可转债', '行业板块', '概念板块', '期货', '港股', '热基', '美股'

    返回：
        DataFrame: 包含热榜数据的数据框
    """
    if trade_date is None:
        trade_date = datetime.now().strftime('%Y%m%d')

    try:
        print(f"正在获取同花顺 {trade_date} {market}热榜数据...")

        df = pro.ths_hot(
            trade_date=trade_date,
            market=market,
            fields='trade_date,ts_code,ts_name,rank,pct_change,current_price,hot,concept'
        )

        if df is None or len(df) == 0:
            return None

        df = df.sort_values('rank')
        print(f"✓ 同花顺获取 {len(df)} 条记录\n")
        return df

    except Exception as e:
        print(f"✗ 同花顺获取失败：{e}\n")
        return None


# ==================== 东方财富热榜接口 ====================

def get_dc_hot_data(trade_date=None, market='A股市场', hot_type='人气榜'):
    """
    获取东方财富热榜数据

    参数：
        trade_date (str): 交易日期，格式为 'YYYYMMDD'
        market (str): 热榜类型，默认为 'A股市场'
                     可选: 'A股市场', 'ETF基金', '港股市场', '美股市场'
        hot_type (str): 热点类型，默认为 '人气榜'
                       可选: '人气榜', '飙升榜'

    返回：
        DataFrame: 包含热榜数据的数据框
    """
    if trade_date is None:
        trade_date = datetime.now().strftime('%Y%m%d')

    try:
        print(f"正在获取东方财富 {trade_date} {market} {hot_type}数据...")

        df = pro.dc_hot(
            trade_date=trade_date,
            market=market,
            hot_type=hot_type,
            fields='trade_date,ts_code,ts_name,rank,pct_change,current_price,rank_time'
        )

        if df is None or len(df) == 0:
            return None

        df = df.sort_values('rank')
        print(f"✓ 东方财富获取 {len(df)} 条记录\n")
        return df

    except Exception as e:
        print(f"✗ 东方财富获取失败：{e}\n")
        return None


# ==================== 辅助函数 ====================

def remove_duplicates(df):
    """
    去除重复的股票代码，保留热度值最高的记录
    """
    if df is None or len(df) == 0:
        return df

    # 如果有 'hot' 列就按 hot 排序，否则按 rank 排序
    if 'hot' in df.columns:
        df_unique = df.loc[df.groupby('ts_code')['hot'].idxmax()]
    else:
        df_unique = df.loc[df.groupby('ts_code')['rank'].idxmin()]

    df_unique = df_unique.sort_values('rank')
    return df_unique


def extract_stock_codes(df, remove_dup=True):
    """
    从数据框中提取股票代码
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


def print_comparison_table(ths_df, dc_df, top_n=20):
    """
    并列显示同花顺和东方财富的前N个热股对比
    """
    print("=" * 120)
    print(f"{'排名':<6} {'同花顺热榜':<30} {'涨跌幅(%)':<12} {'东方财富热榜':<30} {'涨跌幅(%)':<12}")
    print("=" * 120)

    ths_list = ths_df.head(top_n).to_dict('records') if ths_df is not None else []
    dc_list = dc_df.head(top_n).to_dict('records') if dc_df is not None else []

    max_rows = max(len(ths_list), len(dc_list))

    for i in range(max_rows):
        rank = i + 1
        ths_info = ""
        ths_pct = ""
        dc_info = ""
        dc_pct = ""

        if i < len(ths_list):
            row = ths_list[i]
            ths_info = f"{row['ts_code']} {row['ts_name']}"
            ths_pct = f"{float(row['pct_change']):.2f}"

        if i < len(dc_list):
            row = dc_list[i]
            dc_info = f"{row['ts_code']} {row['ts_name']}"
            dc_pct = f"{float(row['pct_change']):.2f}"

        print(f"{rank:<6} {ths_info:<30} {ths_pct:<12} {dc_info:<30} {dc_pct:<12}")

    print("=" * 120 + "\n")


def print_top_stocks(df, source_name, top_n=20):
    """
    打印热股信息
    """
    if df is None or len(df) == 0:
        print(f"✗ {source_name} 没有数据可显示\n")
        return

    print(f"\n{source_name} 前 {top_n} 热股：")
    print("-" * 90)
    print(f"{'排名':<6} {'股票代码':<12} {'股票名称':<12} {'涨跌幅(%)':<12} {'当前价格':<12}")
    print("-" * 90)

    for idx, row in df.head(top_n).iterrows():
        print(f"{int(row['rank']):<6} {row['ts_code']:<12} {row['ts_name']:<12} "
              f"{float(row['pct_change']):<12.2f} {float(row['current_price']):<12.2f}")

    print()


def save_to_csv(ths_df, dc_df, date_str):
    """
    保存数据到CSV
    """
    import os
    os.makedirs('hot_stocks_analysis/data', exist_ok=True)

    if ths_df is not None:
        try:
            filename = f'hot_stocks_analysis/data/hot_stocks_tonghuashun_{date_str}.csv'
            ths_df.to_csv(filename, index=False, encoding='utf-8')
            print(f"✓ 同花顺数据已保存到 {filename}")
        except Exception as e:
            print(f"✗ 同花顺保存失败：{e}")

    if dc_df is not None:
        try:
            filename = f'hot_stocks_analysis/data/hot_stocks_eastmoney_{date_str}.csv'
            dc_df.to_csv(filename, index=False, encoding='utf-8')
            print(f"✓ 东方财富数据已保存到 {filename}")
        except Exception as e:
            print(f"✗ 东方财富保存失败：{e}")


def save_stock_codes(ths_codes, dc_codes, date_str):
    """
    保存股票代码到文件
    """
    import os
    os.makedirs('hot_stocks_analysis/data', exist_ok=True)

    # 保存同花顺代码
    if ths_codes:
        try:
            filename = f'hot_stocks_analysis/data/stock_codes_tonghuashun_{date_str}.txt'
            with open(filename, 'w', encoding='utf-8') as f:
                for code in ths_codes:
                    f.write(code + '\n')
            print(f"✓ 同花顺代码已保存到 {filename}")

            filename = f'hot_stocks_analysis/data/stock_codes_tonghuashun_{date_str}.json'
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({'source': '同花顺', 'stock_codes': ths_codes, 'count': len(ths_codes)},
                         f, ensure_ascii=False, indent=2)
            print(f"✓ 同花顺代码已保存到 {filename}")
        except Exception as e:
            print(f"✗ 同花顺代码保存失败：{e}")

    # 保存东方财富代码
    if dc_codes:
        try:
            filename = f'hot_stocks_analysis/data/stock_codes_eastmoney_{date_str}.txt'
            with open(filename, 'w', encoding='utf-8') as f:
                for code in dc_codes:
                    f.write(code + '\n')
            print(f"✓ 东方财富代码已保存到 {filename}")

            filename = f'hot_stocks_analysis/data/stock_codes_eastmoney_{date_str}.json'
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({'source': '东方财富', 'stock_codes': dc_codes, 'count': len(dc_codes)},
                         f, ensure_ascii=False, indent=2)
            print(f"✓ 东方财富代码已保存到 {filename}")
        except Exception as e:
            print(f"✗ 东方财富代码保存失败：{e}")

    # 保存合并的代码（去重）
    if ths_codes or dc_codes:
        try:
            all_codes = list(set(ths_codes + dc_codes))
            all_codes.sort()
            filename = f'hot_stocks_analysis/data/stock_codes_merged_{date_str}.txt'
            with open(filename, 'w', encoding='utf-8') as f:
                for code in all_codes:
                    f.write(code + '\n')
            print(f"✓ 合并代码已保存到 {filename} (共 {len(all_codes)} 只股票)")

            filename = f'hot_stocks_analysis/data/stock_codes_merged_{date_str}.json'
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({'source': '同花顺+东方财富', 'stock_codes': all_codes, 'count': len(all_codes)},
                         f, ensure_ascii=False, indent=2)
            print(f"✓ 合并代码已保存到 {filename}")
        except Exception as e:
            print(f"✗ 合并代码保存失败：{e}")


def main():
    """
    主函数
    """
    print("\n" + "=" * 120)
    print("热榜股票代码获取工具 - 双源版本（同花顺 + 东方财富）")
    print("=" * 120 + "\n")

    # 自动查找最近的交易日
    trade_date = find_latest_trading_day()
    print(f"数据日期：{trade_date}\n")

    # 获取同花顺热榜数据
    print("[1/4] 获取同花顺热榜数据...\n")
    ths_df = get_ths_hot_data(trade_date=trade_date, market='热股')

    # 如果同花顺没有数据，往前查找
    if ths_df is None:
        print("同花顺当前日期无数据，向前查找...\n")
        current_date = datetime.now()
        for i in range(1, 15):
            check_date = current_date - timedelta(days=i)
            if check_date.weekday() < 5:
                trade_date = check_date.strftime('%Y%m%d')
                ths_df = get_ths_hot_data(trade_date=trade_date, market='热股')
                if ths_df is not None:
                    print(f"已切换到数据日期：{trade_date}\n")
                    break

    # 获取东方财富热榜数据
    print("[2/4] 获取东方财富热榜数据...\n")
    dc_df = get_dc_hot_data(trade_date=trade_date, market='A股市场', hot_type='人气榜')

    # 如果东方财富没有数据，往前查找
    if dc_df is None:
        print("东方财富当前日期无数据，向前查找...\n")
        current_date = datetime.now()
        for i in range(1, 15):
            check_date = current_date - timedelta(days=i)
            if check_date.weekday() < 5:
                check_date_str = check_date.strftime('%Y%m%d')
                dc_df = get_dc_hot_data(trade_date=check_date_str, market='A股市场', hot_type='人气榜')
                if dc_df is not None:
                    break

    # 处理数据
    print("[3/4] 处理数据...\n")
    ths_unique = remove_duplicates(ths_df) if ths_df is not None else None
    dc_unique = remove_duplicates(dc_df) if dc_df is not None else None

    ths_codes = extract_stock_codes(ths_unique, remove_dup=False) if ths_unique is not None else []
    dc_codes = extract_stock_codes(dc_unique, remove_dup=False) if dc_unique is not None else []

    # 显示数据
    print("=" * 120)
    print("数据统计")
    print("=" * 120)
    print(f"同花顺：{len(ths_codes)} 只股票（去重后）")
    print(f"东方财富：{len(dc_codes)} 只股票（去重后）")
    print(f"两个平台都出现：{len(set(ths_codes) & set(dc_codes))} 只股票")
    print(f"合并后总计：{len(set(ths_codes + dc_codes))} 只股票\n")

    # 显示对比
    if ths_unique is not None and dc_unique is not None:
        print_comparison_table(ths_unique, dc_unique, top_n=15)

    # 分别显示排行
    print_top_stocks(ths_unique, "同花顺热榜", top_n=15)
    print_top_stocks(dc_unique, "东方财富热榜", top_n=15)

    # 显示代码列表
    print("=" * 120)
    print("同花顺热榜股票代码（前30个）")
    print("=" * 120)
    for i, code in enumerate(ths_codes[:30]):
        print(f"{code:<12}", end="")
        if (i + 1) % 5 == 0:
            print()
    if len(ths_codes) % 5 != 0:
        print()
    print()

    print("=" * 120)
    print("东方财富热榜股票代码（前30个）")
    print("=" * 120)
    for i, code in enumerate(dc_codes[:30]):
        print(f"{code:<12}", end="")
        if (i + 1) % 5 == 0:
            print()
    if len(dc_codes) % 5 != 0:
        print()
    print()

    # 保存数据
    print("[4/4] 保存数据文件...\n")
    save_to_csv(ths_unique, dc_unique, trade_date)
    save_stock_codes(ths_codes, dc_codes, trade_date)

    print("\n" + "=" * 120)
    print("✓ 数据获取完成！")
    print("=" * 120 + "\n")

    return {
        'ths_codes': ths_codes,
        'dc_codes': dc_codes,
        'merged_codes': list(set(ths_codes + dc_codes)),
        'trade_date': trade_date
    }


if __name__ == '__main__':
    main()

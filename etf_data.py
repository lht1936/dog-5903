import os
import akshare as ak
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Optional

os.environ['HTTP_PROXY'] = ''
os.environ['HTTPS_PROXY'] = ''
os.environ['http_proxy'] = ''
os.environ['https_proxy'] = ''
os.environ['NO_PROXY'] = '*'

MOCK_ETF_DATA = [
    {
        'code': '513500',
        'name': '标普500ETF',
        'price': 1.256,
        'iopv': 1.235,
        'premium_rate': 1.70,
        'discount_rate': -1.70,
        'change_percent': 0.85,
        'change_amount': 0.011,
        'volume': 15234567,
        'turnover': 191345678.90,
        'open': 1.245,
        'high': 1.262,
        'low': 1.240,
        'prev_close': 1.245,
        'turnover_rate': 2.35,
        'date': datetime.now().strftime('%Y-%m-%d'),
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'code': '513100',
        'name': '纳指100ETF',
        'price': 0.987,
        'iopv': 0.972,
        'premium_rate': 1.54,
        'discount_rate': -1.54,
        'change_percent': 1.23,
        'change_amount': 0.012,
        'volume': 23456789,
        'turnover': 231523456.78,
        'open': 0.975,
        'high': 0.992,
        'low': 0.970,
        'prev_close': 0.975,
        'turnover_rate': 3.12,
        'date': datetime.now().strftime('%Y-%m-%d'),
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'code': '159941',
        'name': '纳指ETF',
        'price': 0.856,
        'iopv': 0.845,
        'premium_rate': 1.30,
        'discount_rate': -1.30,
        'change_percent': -0.45,
        'change_amount': -0.004,
        'volume': 8765432,
        'turnover': 75032098.76,
        'open': 0.860,
        'high': 0.862,
        'low': 0.853,
        'prev_close': 0.860,
        'turnover_rate': 1.85,
        'date': datetime.now().strftime('%Y-%m-%d'),
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'code': '513030',
        'name': '德国ETF',
        'price': 1.432,
        'iopv': 1.418,
        'premium_rate': 0.99,
        'discount_rate': -0.99,
        'change_percent': 0.56,
        'change_amount': 0.008,
        'volume': 5678901,
        'turnover': 81318862.32,
        'open': 1.424,
        'high': 1.438,
        'low': 1.420,
        'prev_close': 1.424,
        'turnover_rate': 1.45,
        'date': datetime.now().strftime('%Y-%m-%d'),
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'code': '513520',
        'name': '日经ETF',
        'price': 2.156,
        'iopv': 2.140,
        'premium_rate': 0.75,
        'discount_rate': -0.75,
        'change_percent': 0.32,
        'change_amount': 0.007,
        'volume': 12345678,
        'turnover': 266234567.89,
        'open': 2.149,
        'high': 2.162,
        'low': 2.145,
        'prev_close': 2.149,
        'turnover_rate': 2.68,
        'date': datetime.now().strftime('%Y-%m-%d'),
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'code': '159920',
        'name': '恒生ETF',
        'price': 1.085,
        'iopv': 1.079,
        'premium_rate': 0.56,
        'discount_rate': -0.56,
        'change_percent': -0.78,
        'change_amount': -0.009,
        'volume': 34567890,
        'turnover': 375056789.12,
        'open': 1.094,
        'high': 1.096,
        'low': 1.082,
        'prev_close': 1.094,
        'turnover_rate': 4.23,
        'date': datetime.now().strftime('%Y-%m-%d'),
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'code': '510300',
        'name': '沪深300ETF',
        'price': 4.125,
        'iopv': 4.123,
        'premium_rate': 0.05,
        'discount_rate': -0.05,
        'change_percent': 0.95,
        'change_amount': 0.039,
        'volume': 56789012,
        'turnover': 2342345678.90,
        'open': 4.086,
        'high': 4.135,
        'low': 4.075,
        'prev_close': 4.086,
        'turnover_rate': 5.67,
        'date': datetime.now().strftime('%Y-%m-%d'),
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'code': '510500',
        'name': '中证500ETF',
        'price': 5.432,
        'iopv': 5.430,
        'premium_rate': 0.04,
        'discount_rate': -0.04,
        'change_percent': 1.05,
        'change_amount': 0.057,
        'volume': 45678901,
        'turnover': 2481234567.89,
        'open': 5.375,
        'high': 5.450,
        'low': 5.360,
        'prev_close': 5.375,
        'turnover_rate': 4.89,
        'date': datetime.now().strftime('%Y-%m-%d'),
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
]


def generate_mock_history(base_price: float, days: int = 10) -> List[Dict]:
    """
    生成模拟历史数据
    
    Args:
        base_price: 基准价格
        days: 天数
        
    Returns:
        历史数据列表
    """
    history = []
    current_price = base_price
    np.random.seed(hash(base_price) % 10000)
    
    for i in range(days):
        date = (datetime.now() - timedelta(days=days - 1 - i)).strftime('%Y-%m-%d')
        change_percent = np.random.uniform(-3, 3)
        change_amount = current_price * change_percent / 100
        current_price = current_price + change_amount
        
        history.append({
            'date': date,
            'close_price': round(current_price, 3),
            'change_percent': round(change_percent, 2)
        })
    
    return history


def get_etf_premium_rank(top_n: int = 10) -> List[Dict]:
    """
    获取A股ETF溢价率排行榜
    
    Args:
        top_n: 返回前N名ETF
        
    Returns:
        包含ETF基本信息和溢价率的列表
    """
    try:
        df = ak.fund_etf_spot_em()
        
        if df is None or df.empty:
            print("获取到的ETF数据为空，使用模拟数据")
            return MOCK_ETF_DATA[:top_n]
        
        df = df.rename(columns={
            '代码': 'code',
            '名称': 'name',
            '最新价': 'price',
            'IOPV实时估值': 'iopv',
            '基金折价率': 'discount_rate',
            '涨跌幅': 'change_percent',
            '涨跌额': 'change_amount',
            '成交量': 'volume',
            '成交额': 'turnover',
            '开盘价': 'open',
            '最高价': 'high',
            '最低价': 'low',
            '昨收': 'prev_close',
            '换手率': 'turnover_rate',
            '数据日期': 'date',
            '更新时间': 'update_time'
        })
        
        df['premium_rate'] = -df['discount_rate']
        
        df = df.dropna(subset=['premium_rate'])
        
        df_sorted = df.sort_values(by='premium_rate', ascending=False)
        
        result = []
        for _, row in df_sorted.head(top_n).iterrows():
            result.append({
                'code': str(row['code']),
                'name': str(row['name']),
                'price': float(row['price']) if pd.notna(row['price']) else 0,
                'iopv': float(row['iopv']) if pd.notna(row['iopv']) else 0,
                'premium_rate': float(row['premium_rate']) if pd.notna(row['premium_rate']) else 0,
                'discount_rate': float(row['discount_rate']) if pd.notna(row['discount_rate']) else 0,
                'change_percent': float(row['change_percent']) if pd.notna(row['change_percent']) else 0,
                'change_amount': float(row['change_amount']) if pd.notna(row['change_amount']) else 0,
                'volume': float(row['volume']) if pd.notna(row['volume']) else 0,
                'turnover': float(row['turnover']) if pd.notna(row['turnover']) else 0,
                'open': float(row['open']) if pd.notna(row['open']) else 0,
                'high': float(row['high']) if pd.notna(row['high']) else 0,
                'low': float(row['low']) if pd.notna(row['low']) else 0,
                'prev_close': float(row['prev_close']) if pd.notna(row['prev_close']) else 0,
                'turnover_rate': float(row['turnover_rate']) if pd.notna(row['turnover_rate']) else 0,
                'date': str(row['date']) if pd.notna(row['date']) else '',
                'update_time': str(row['update_time']) if pd.notna(row['update_time']) else ''
            })
        
        return result
    except Exception as e:
        print(f"获取ETF溢价率排行榜失败: {e}，使用模拟数据")
        return MOCK_ETF_DATA[:top_n]


def get_etf_historical_premium(symbol: str, days: int = 10) -> Optional[List[Dict]]:
    """
    获取单个ETF过去N天的历史溢价率数据
    
    Args:
        symbol: ETF代码
        days: 获取多少天的数据
        
    Returns:
        包含日期和溢价率的历史数据列表
    """
    try:
        end_date = datetime.now().strftime('%Y%m%d')
        start_date = (datetime.now() - timedelta(days=days*2)).strftime('%Y%m%d')
        
        df_hist = ak.fund_etf_hist_em(
            symbol=symbol,
            period='daily',
            start_date=start_date,
            end_date=end_date,
            adjust=''
        )
        
        if df_hist is None or df_hist.empty:
            print(f"获取ETF {symbol} 历史数据为空，使用模拟数据")
            for etf in MOCK_ETF_DATA:
                if etf['code'] == symbol:
                    return generate_mock_history(etf['price'], days)
            return generate_mock_history(1.0, days)
        
        df_hist = df_hist.rename(columns={
            '日期': 'date',
            '收盘': 'close_price',
            '涨跌幅': 'change_percent'
        })
        
        df_hist = df_hist.tail(days)
        
        result = []
        for _, row in df_hist.iterrows():
            result.append({
                'date': str(row['date']),
                'close_price': float(row['close_price']) if pd.notna(row['close_price']) else 0,
                'change_percent': float(row['change_percent']) if pd.notna(row['change_percent']) else 0
            })
        
        return result
    except Exception as e:
        print(f"获取ETF {symbol} 历史数据失败: {e}，使用模拟数据")
        for etf in MOCK_ETF_DATA:
            if etf['code'] == symbol:
                return generate_mock_history(etf['price'], days)
        return generate_mock_history(1.0, days)


def get_etf_basic_info(symbol: str) -> Optional[Dict]:
    """
    获取单个ETF的基本信息
    
    Args:
        symbol: ETF代码
        
    Returns:
        ETF基本信息字典
    """
    try:
        all_etf = ak.fund_etf_spot_em()
        
        if all_etf is None or all_etf.empty:
            print(f"获取ETF列表为空，使用模拟数据")
            for etf in MOCK_ETF_DATA:
                if etf['code'] == symbol:
                    return etf.copy()
            return None
        
        etf_row = all_etf[all_etf['代码'] == symbol]
        
        if etf_row.empty:
            print(f"未找到ETF {symbol}，检查模拟数据")
            for etf in MOCK_ETF_DATA:
                if etf['code'] == symbol:
                    return etf.copy()
            return None
        
        row = etf_row.iloc[0]
        
        return {
            'code': str(row['代码']),
            'name': str(row['名称']),
            'price': float(row['最新价']) if pd.notna(row['最新价']) else 0,
            'iopv': float(row['IOPV实时估值']) if pd.notna(row['IOPV实时估值']) else 0,
            'premium_rate': -float(row['基金折价率']) if pd.notna(row['基金折价率']) else 0,
            'discount_rate': float(row['基金折价率']) if pd.notna(row['基金折价率']) else 0,
            'change_percent': float(row['涨跌幅']) if pd.notna(row['涨跌幅']) else 0,
            'change_amount': float(row['涨跌额']) if pd.notna(row['涨跌额']) else 0,
            'volume': float(row['成交量']) if pd.notna(row['成交量']) else 0,
            'turnover': float(row['成交额']) if pd.notna(row['成交额']) else 0,
            'date': str(row['数据日期']) if pd.notna(row['数据日期']) else '',
            'update_time': str(row['更新时间']) if pd.notna(row['更新时间']) else ''
        }
    except Exception as e:
        print(f"获取ETF {symbol} 基本信息失败: {e}，使用模拟数据")
        for etf in MOCK_ETF_DATA:
            if etf['code'] == symbol:
                return etf.copy()
        return None


if __name__ == "__main__":
    print("测试获取ETF溢价率排行榜...")
    rank = get_etf_premium_rank(top_n=5)
    for i, etf in enumerate(rank):
        print(f"{i+1}. {etf['code']} {etf['name']} - 溢价率: {etf['premium_rate']:.2f}%, 涨跌幅: {etf['change_percent']:.2f}%")
    
    if rank:
        print(f"\n测试获取 {rank[0]['code']} {rank[0]['name']} 的历史数据...")
        history = get_etf_historical_premium(rank[0]['code'], days=10)
        if history:
            for h in history:
                print(f"{h['date']}: 收盘价 {h['close_price']}, 涨跌幅 {h['change_percent']}%")

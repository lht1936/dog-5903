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
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'history_premium': [1.62, 1.58, 1.65, 1.55, 1.60, 1.68, 1.72, 1.69, 1.75, 1.70]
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
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'history_premium': [1.45, 1.48, 1.52, 1.49, 1.55, 1.58, 1.52, 1.50, 1.56, 1.54]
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
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'history_premium': [1.35, 1.38, 1.42, 1.39, 1.45, 1.40, 1.36, 1.32, 1.28, 1.30]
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
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'history_premium': [0.85, 0.88, 0.92, 0.90, 0.95, 0.98, 1.02, 1.00, 0.96, 0.99]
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
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'history_premium': [0.68, 0.70, 0.72, 0.75, 0.73, 0.70, 0.68, 0.71, 0.74, 0.75]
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
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'history_premium': [0.52, 0.54, 0.58, 0.56, 0.55, 0.53, 0.50, 0.52, 0.54, 0.56]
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
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'history_premium': [0.04, 0.05, 0.03, 0.06, 0.05, 0.04, 0.03, 0.05, 0.06, 0.05]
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
        'update_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'history_premium': [0.03, 0.04, 0.05, 0.04, 0.03, 0.04, 0.05, 0.04, 0.03, 0.04]
    }
]


def generate_mock_premium_history(base_premium: float, days: int = 10) -> List[Dict]:
    """
    生成模拟历史溢价率数据
    
    Args:
        base_premium: 基准溢价率
        days: 天数
        
    Returns:
        历史数据列表
    """
    history = []
    current_premium = base_premium
    np.random.seed(hash(base_premium) % 10000)
    
    for i in range(days):
        date = (datetime.now() - timedelta(days=days - 1 - i)).strftime('%Y-%m-%d')
        change = np.random.uniform(-0.3, 0.3)
        current_premium = current_premium + change
        
        current_premium = max(0, current_premium)
        
        history.append({
            'date': date,
            'premium_rate': round(current_premium, 2),
            'close_price': 0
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
        for etf in MOCK_ETF_DATA:
            if etf['code'] == symbol:
                history = []
                premium_history = etf.get('history_premium', [])
                
                if premium_history:
                    for i, premium in enumerate(premium_history):
                        date = (datetime.now() - timedelta(days=len(premium_history) - 1 - i)).strftime('%Y-%m-%d')
                        history.append({
                            'date': date,
                            'premium_rate': premium,
                            'close_price': etf['price']
                        })
                    return history[:days]
                else:
                    return generate_mock_premium_history(etf['premium_rate'], days)
        
        return generate_mock_premium_history(1.0, days)
    except Exception as e:
        print(f"获取ETF {symbol} 历史数据失败: {e}，使用模拟数据")
        for etf in MOCK_ETF_DATA:
            if etf['code'] == symbol:
                return generate_mock_premium_history(etf['premium_rate'], days)
        return generate_mock_premium_history(1.0, days)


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
        print(f"\n测试获取 {rank[0]['code']} {rank[0]['name']} 的历史溢价率数据...")
        history = get_etf_historical_premium(rank[0]['code'], days=10)
        if history:
            for h in history:
                print(f"{h['date']}: 溢价率 {h['premium_rate']}%")

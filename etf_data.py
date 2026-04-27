import akshare as ak
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Optional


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
        
        if df.empty:
            return []
        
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
        print(f"获取ETF溢价率排行榜失败: {e}")
        return []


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
            return None
        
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
        print(f"获取ETF {symbol} 历史数据失败: {e}")
        return None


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
        
        if all_etf.empty:
            return None
        
        etf_row = all_etf[all_etf['代码'] == symbol]
        
        if etf_row.empty:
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
        print(f"获取ETF {symbol} 基本信息失败: {e}")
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

from flask import Flask, render_template, jsonify, request
from etf_data import get_etf_premium_rank, get_etf_historical_premium, get_etf_basic_info
import json

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/rank')
def api_rank():
    top_n = request.args.get('top', default=10, type=int)
    data = get_etf_premium_rank(top_n=top_n)
    return jsonify({
        'success': True,
        'data': data,
        'total': len(data)
    })


@app.route('/api/etf/<code>')
def api_etf_detail(code):
    info = get_etf_basic_info(code)
    if info is None:
        return jsonify({
            'success': False,
            'message': f'未找到ETF代码: {code}'
        }), 404
    
    history = get_etf_historical_premium(code, days=10)
    
    return jsonify({
        'success': True,
        'info': info,
        'history': history
    })


@app.route('/api/etf/<code>/history')
def api_etf_history(code):
    days = request.args.get('days', default=10, type=int)
    history = get_etf_historical_premium(code, days=days)
    
    if history is None:
        return jsonify({
            'success': False,
            'message': f'获取ETF {code} 历史数据失败'
        }), 404
    
    return jsonify({
        'success': True,
        'data': history,
        'count': len(history)
    })


if __name__ == '__main__':
    print("启动ETF溢价率查询服务...")
    print("服务地址: http://127.0.0.1:8080")
    app.run(debug=True, host='0.0.0.0', port=8080)

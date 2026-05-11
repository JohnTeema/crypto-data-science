from flask import Flask, jsonify
import sqlite3
import requests
import pandas as pd
from datetime import datetime

# Create Flask app
app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return jsonify({
        'message': 'Welcome to Crypto API!',
        'endpoints': [
            '/prices - Get live crypto prices',
            '/history - Get historical Bitcoin data',
            '/stats - Get Bitcoin statistics'
        ]
    })


@app.route('/prices')
def get_prices():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        'ids': 'bitcoin,ethereum,solana,binancecoin',
        'vs_currencies': 'usd',
        'include_24hr_change': 'true',
        'include_market_cap': 'true'
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    # Format the response
    prices = {}
    for crypto, values in data.items():
        prices[crypto] = {
            'price': values['usd'],
            'change_24h': round(values['usd_24h_change'], 2),
            'market_cap': values['usd_market_cap']
        }
    
    return jsonify({
        'status': 'success',
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'data': prices
    })

@app.route('/stats')
def get_stats():
    conn = sqlite3.connect('crypto.db')
    
    stats = pd.read_sql("""
        SELECT 
            MAX(Close) as highest_price,
            MIN(Close) as lowest_price,
            AVG(Close) as average_price,
            COUNT(*) as total_days
        FROM crypto_prices
    """, conn)
    
    conn.close()
    
    return jsonify({
        'status': 'success',
        'bitcoin_stats_since_2022': {
            'highest_price': round(stats['highest_price'][0], 2),
            'lowest_price': round(stats['lowest_price'][0], 2),
            'average_price': round(stats['average_price'][0], 2),
            'total_days': int(stats['total_days'][0])
        }
    })

@app.route('/history')
def get_history():
    conn = sqlite3.connect('crypto.db')
    
    history = pd.read_sql("""
        SELECT Date, Close 
        FROM crypto_prices 
        ORDER BY Date DESC
        LIMIT 30
    """, conn)
    
    conn.close()
    
    # Convert to list of dictionaries
    history_list = []
    for _, row in history.iterrows():
        history_list.append({
            'date': str(row['Date']),
            'price': round(row['Close'], 2)
        })
    
    return jsonify({
        'status': 'success',
        'crypto': 'Bitcoin',
        'last_30_days': history_list
    })

if __name__ == '__main__':
    app.run(debug=True)
import requests
import json
import pandas as pd

# CoinGecko API endpoint
url = "https://api.coingecko.com/api/v3/simple/price"

# Parameters - what we're asking for
params = {
    'ids': 'bitcoin,ethereum,solana,binancecoin',
    'vs_currencies': 'usd',
    'include_24hr_change': 'true',
    'include_market_cap': 'true'
}

# Make the API call
response = requests.get(url, params=params)

# Check if it worked
print(f"Status Code: {response.status_code}")
print(f"Raw Response: {response.text}")

# Parse the JSON response
data = response.json()

# Make it readable
for crypto, values in data.items():
    print(f"""
Crypto: {crypto.upper()}
Price: ${values['usd']:,}
24h Change: {values['usd_24h_change']:.2f}%
Market Cap: ${values['usd_market_cap']:,.0f}
""")

# Save live data to database
import sqlite3
from datetime import datetime

conn = sqlite3.connect('crypto.db')

# Create table FIRST before inserting
conn.execute("""
    CREATE TABLE IF NOT EXISTS live_prices (
        crypto TEXT,
        price REAL,
        change_24h REAL,
        market_cap REAL,
        timestamp TEXT
    )
""")

# Now insert the data
for crypto, values in data.items():
    conn.execute("""
        INSERT INTO live_prices 
        (crypto, price, change_24h, market_cap, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        crypto,
        values['usd'],
        values['usd_24h_change'],
        values['usd_market_cap'],
        datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    ))

conn.commit()

# Read it back
result = pd.read_sql("SELECT * FROM live_prices", conn)
print("\nData saved to database:")
print(result)

conn.close()
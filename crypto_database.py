import yfinance as yf
import pandas as pd
import sqlite3

# Connect to database (creates it if it doesn't exist)
conn = sqlite3.connect('crypto.db')
cursor = conn.cursor()

print("Database connected successfully!")

# Fetch Bitcoin data
# Fetch Bitcoin data
btc = yf.download('BTC-USD', start='2022-01-01', end='2026-05-11', auto_adjust=True)

# Flatten columns if needed
if isinstance(btc.columns, pd.MultiIndex):
    btc.columns = btc.columns.get_level_values(0)

btc = btc[['Close']].reset_index()
btc.columns = ['Date', 'Close']
btc['Crypto'] = 'BTC'

print(btc.head())

# Save data to database
btc.to_sql('crypto_prices', conn, if_exists='replace', index=False)

print("Data saved to database successfully!")

# Now let's query it using SQL
query = "SELECT * FROM crypto_prices LIMIT 5"
result = pd.read_sql(query, conn)
print(result)

# Most expensive Bitcoin days
query1 = "SELECT Date, Close FROM crypto_prices ORDER BY Close DESC LIMIT 5"
print("Top 5 Highest Bitcoin Prices:")
print(pd.read_sql(query1, conn))

# Cheapest Bitcoin days
query2 = "SELECT Date, Close FROM crypto_prices ORDER BY Close ASC LIMIT 5"
print("\nTop 5 Lowest Bitcoin Prices:")
print(pd.read_sql(query2, conn))

# Average Bitcoin price
query3 = "SELECT AVG(Close) as Average_Price FROM crypto_prices"
print("\nAverage Bitcoin Price Since 2022:")
print(pd.read_sql(query3, conn))

# Filter - Only show days where Bitcoin was above $100,000
query4 = """
SELECT Date, Close 
FROM crypto_prices 
WHERE Close > 100000 
ORDER BY Date ASC
"""
print("Days Bitcoin was above $100,000:")
result4 = pd.read_sql(query4, conn)
print(result4)
print(f"Total days above $100k: {len(result4)}")

# Close the connection
conn.close()
print("\nDatabase connection closed!")

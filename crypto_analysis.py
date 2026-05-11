import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

matplotlib.use('Agg')

# Define the cryptocurrencies we want to analyze
cryptos = ['BTC-USD', 'ETH-USD', 'SOL-USD', 'BNB-USD']

# Fetch data for all of them at once
data = yf.download(cryptos, start='2022-01-01', end='2026-05-11')

# Get only the closing prices
closing_prices = data['Close']

print(closing_prices.head())
print(closing_prices.shape)

# Check for missing values
print("Missing values:")
print(closing_prices.isnull().sum())

# Calculate percentage returns
returns = closing_prices.pct_change()

# Calculate total return for each crypto
total_returns = ((closing_prices.iloc[-1] - closing_prices.iloc[0]) / closing_prices.iloc[0]) * 100

print("\nTotal Return Since 2022:")
print(total_returns)

# Plot all crypto prices on one chart
plt.figure(figsize=(14, 7))

for crypto in closing_prices.columns:
    plt.plot(closing_prices.index, closing_prices[crypto], label=crypto)

plt.title('Cryptocurrency Prices Since 2022')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.legend()
plt.savefig('crypto_comparison.png')
print('Chart saved as crypto_comparison.png')

# Normalize prices to 100 at start date
normalized = (closing_prices / closing_prices.iloc[0]) * 100

plt.figure(figsize=(14, 7))

for crypto in normalized.columns:
    plt.plot(normalized.index, normalized[crypto], label=crypto)

plt.title('Cryptocurrency Performance Since 2022 (Normalized)')
plt.xlabel('Date')
plt.ylabel('Growth (Starting at 100)')
plt.legend()
plt.savefig('crypto_normalized.png')
print('Chart saved as crypto_normalized.png')

# Make a copy of our data to practice cleaning
dirty_data = closing_prices.copy()

# Intentionally introduce messy data
dirty_data.iloc[10] = None  # missing row
dirty_data.iloc[50] = None  # another missing row
dirty_data.iloc[100] = None  # another missing row

print("Before cleaning - Missing values:")
print(dirty_data.isnull().sum())

# Option 1 - Forward fill missing values
cleaned_data = dirty_data.ffill()

print("After cleaning - Missing values:")
print(cleaned_data.isnull().sum())

print("\nRows that were fixed:")
print(cleaned_data.iloc[9:12])
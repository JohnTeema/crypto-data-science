import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib
import matplotlib.pyplot as plt
matplotlib.use('Agg')

btc_data = yf.download('BTC-USD', start='2020-01-01', end='2026-05-07')
print(btc_data.head())


btc_data['Price_Tomorrow'] = btc_data['Close'].shift(-1)
btc_data = btc_data.dropna()
X = btc_data[['Close']].values
y = btc_data['Price_Tomorrow'].values
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression() 
model.fit(X_train, y_train) 
y_pred = model.predict(X_test)

from sklearn.metrics import mean_squared_error, r2_score 
mse = mean_squared_error(y_test, y_pred) 
r2 = r2_score(y_test, y_pred) 
print(f'Mean Squared Error: {mse}') 
print(f'R-squared Score: {r2}')
plt.figure(figsize=(12, 6))
plt.plot(y_test, color='blue', label='Actual Bitcoin Price')
plt.plot(y_pred, color='red', label='Predicted Bitcoin Price')
plt.title('Bitcoin Price Prediction')
plt.xlabel('Days')
plt.ylabel('Price (USD)')
plt.legend()
plt.savefig('bitcoin_prediction.png')
print('Chart saved as bitcoin_prediction.png')

print(btc_data.info())
print(btc_data.describe())
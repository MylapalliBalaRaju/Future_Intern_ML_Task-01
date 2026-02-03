import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
df = pd.read_csv("sales.csv", encoding="latin1")
df['Order Date'] = pd.to_datetime(
    df['Order Date'],
    format='mixed',
    errors='coerce')
df = df.sort_values('Order Date')
print(df.head())
monthly_sales = (
    df.resample('M', on='Order Date')['Sales']
    .sum()
    .reset_index())
print(monthly_sales.head())
monthly_sales['Month'] = monthly_sales['Order Date'].dt.month
monthly_sales['Year'] = monthly_sales['Order Date'].dt.year
X = monthly_sales[['Month', 'Year']]
y = monthly_sales['Sales']
split = int(len(monthly_sales) * 0.8)
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
print(f"Mean Absolute Error: {mae:.2f}")
last_date = monthly_sales['Order Date'].max()
future_dates = pd.date_range(
    start=last_date + pd.offsets.MonthEnd(1),
    periods=6,
    freq='ME')
future_df = pd.DataFrame({
    'Order Date': future_dates})
future_df['Month'] = future_df['Order Date'].dt.month
future_df['Year'] = future_df['Order Date'].dt.year
future_sales = model.predict(future_df[['Month', 'Year']])
future_df['Predicted Sales'] = future_sales
plt.figure()
plt.plot(monthly_sales['Order Date'], monthly_sales['Sales'], label='Historical Sales')
plt.plot(future_df['Order Date'], future_df['Predicted Sales'], linestyle='--', label='Forecast')
plt.xlabel("Date")
plt.ylabel("Sales")
plt.title("Monthly Sales Forecast")
plt.legend()
plt.show()

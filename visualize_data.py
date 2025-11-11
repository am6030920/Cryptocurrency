import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("bitcoin_cleaned.csv")

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Calculate 7-day rolling average
df["rolling_avg"] = df["price"].rolling(window=7).mean()

# Plot the line chart
plt.figure(figsize=(10,5))
plt.plot(df["date"], df["price"], label="Daily Price", color="blue")
plt.plot(df["date"], df["rolling_avg"], label="7-Day Rolling Avg", color="red")

# Add labels and title
plt.title("Bitcoin Price Trend (with 7-Day Rolling Average)")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.legend()
plt.grid(True)

# Save the chart as an image
plt.savefig("bitcoin_price_trend.png")

# Show the chart
plt.show()

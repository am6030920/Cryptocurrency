import requests
import pandas as pd

coin_id = "bitcoin"
days = "180"

url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
params = {"vs_currency": "usd", "days": days}

response = requests.get(url, params=params)
data = response.json()

df = pd.DataFrame(data["prices"], columns=["timestamp", "price"])
df["date"] = pd.to_datetime(df["timestamp"], unit="ms")

csv_name = f"{coin_id}_data.csv"
df.to_csv(csv_name, index=False)

print(f"✅ {coin_id.capitalize()} data saved successfully as {csv_name}!")
print(df.head())

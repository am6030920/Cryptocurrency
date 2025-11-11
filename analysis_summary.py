import pandas as pd

df = pd.read_csv("bitcoin_cleaned.csv")
print("🔹 Summary Statistics:")
print(df["price"].describe())

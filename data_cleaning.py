import pandas as pd

# 🔹 Load the CSV file
df = pd.read_csv("bitcoin_data.csv")

print("✅ Data loaded successfully!")
print("Shape of data:", df.shape)
print("\n🔹 First 5 rows:")
print(df.head())

# 🔹 Check for missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# 🔹 Drop rows with missing data (if any)
df.dropna(inplace=True)

# 🔹 Convert 'date' column to datetime format
df["date"] = pd.to_datetime(df["date"])

# 🔹 Extract useful date features
df["day"] = df["date"].dt.day
df["month"] = df["date"].dt.month
df["year"] = df["date"].dt.year

# 🔹 Remove duplicates (if any)
df.drop_duplicates(inplace=True)

# 🔹 Save cleaned data
df.to_csv("bitcoin_cleaned.csv", index=False)
print("\n✅ Cleaned data saved successfully as bitcoin_cleaned.csv!")

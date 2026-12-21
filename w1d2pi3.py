import pandas as pd
import os

url = "https://raw.githubusercontent.com/datasets/population/master/data/population.csv"

df = pd.read_csv(url)

# CLEANING: Khali rows hatana aur column ke naam saaf karna
df = df.dropna()
df.columns = df.columns.str.strip()
print("Cleaned Shape:", df.shape)

# EXPORT TO CSV: Cleaned DataFrame ko CSV me save karna
df.to_csv("cleaned_data.csv", index=False)

# EXPORT TO PARQUET: Cleaned DataFrame ko Parquet me save karna
df.to_parquet("cleaned_data.parquet", index=False)

# COMPARE FILE SIZES: Dono files ka size dekhna
csv_size = os.path.getsize("cleaned_data.csv")
parquet_size = os.path.getsize("cleaned_data.parquet")

print("\nCSV File Size:", csv_size, "bytes")
print("Parquet File Size:", parquet_size, "bytes")

if parquet_size < csv_size:
    print("\nParquet file chhota hai!")
else:
    print("\nCSV file chhota hai!")
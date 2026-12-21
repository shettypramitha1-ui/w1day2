import pandas as pd

url = "https://raw.githubusercontent.com/datasets/population/master/data/population.csv"

df = pd.read_csv(url)

# 1. FILTER: Sirf India ka data filter karna
india_df = df[df["Country Name"] == "India"]
print("India Data:")
print(india_df.head(10))

# 2. GROUPBY: Har Year ka average population nikalna
yearly_avg = df.groupby("Year")["Value"].mean()
print("\nYearly Average Population:")
print(yearly_avg.head(10))

# 3. MERGE: Country Code ke saath Continent jodna
# Pehle ek chhota sa dusra DataFrame banate hain
continent_df = pd.DataFrame({
    "Country Code": ["IND", "USA", "CHN"],
    "Continent": ["Asia", "North America", "Asia"]
})

# Ab dono DataFrame ko Country Code se merge karte hain
merged_df = pd.merge(df, continent_df, on="Country Code", how="inner")
print("\nMerged Data:")
print(merged_df.head(10))

# 4. PIVOT_TABLE: Country Name rows me, Year columns me, Value average me
pivot_df = pd.pivot_table(df, values="Value", index="Country Name", columns="Year", aggfunc="mean")
print("\nPivot Table:")
print(pivot_df.head(10))
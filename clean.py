# Reflection
# 1. fill feels the most ambiguous because it feels like replacing missing values with a single on or average can mess with
# the dataset and skew results. I would wnat to  why the information is missing in the first place.

# 2. I think my comments are clear enough to show what I did for each cleaning decision and it lets someone whos unfamiliar
# with the code or dataset to understand it.

# 3. The most standout thing was that the revenue was negative so I thought it was an error but it turns out it was calculated 
# as a return from a customer.

# Exercise 1
import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())

# Exercise 3
print("Shape before cleaning:", df.shape)

# Drop rows missing essential information because orders cannot be properly identified without it.
df = df.dropna(subset=["order_id", "order_date"])

# Fill missing quantities with the rounded mean to retain usable sales records.
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean().round()
)

# Remove currency symbols so the mean can be calculated.
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)

# Fill missing prices with the mean to retain records that would otherwise be lost.
df["unit_price"] = df["unit_price"].fillna(
    df["unit_price"].mean()
)

print("Shape after cleaning:", df.shape)
print(df.isnull().sum())

# Exercise 4
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("Invalid dates:", df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print(df.dtypes)

# Exercise 5
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# Exercise 6
print(df.describe())

# Negative revenue may initially look like an error, but it represents customer returns and should be kept.

# A quantity sold of 9999 is unusually high because it is a placeholder rather than an actual purchase.

# Remove placeholder quantities because they would incorrectly inflate sales and revenue statistics.
df = df[df["quantity_sold"] != 9999]

print("Shape after removing placeholders:", df.shape)

# Exercise 7
df.to_csv("data/clean_sales.csv", index=False)

clean_df = pd.read_csv("data/clean_sales.csv")

clean_df.info()

clean_df = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

clean_df.info()
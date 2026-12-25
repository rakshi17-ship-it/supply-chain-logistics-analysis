import pandas as pd
import numpy as np

# 1. Load dataset
df = pd.read_csv(
    "DataCoSupplyChainDataset.csv",
    encoding="latin1"
)

print("Original shape:", df.shape)

# 2. Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
    .str.strip("_")
)

# 3. Remove unnecessary columns
columns_to_drop = [
    "customer_email",
    "customer_password",
    "customer_fname",
    "customer_lname",
    "customer_street",
    "customer_zipcode",
    "order_zipcode",
    "product_description",
    "product_image"
]

df = df.drop(columns=columns_to_drop)

# 4. Rename columns
df = df.rename(columns={
    "order_date_dateorders": "order_date",
    "shipping_date_dateorders": "shipping_date",
    "days_for_shipping_real": "actual_shipping_days",
    "days_for_shipment_scheduled": "scheduled_shipping_days"
})

# 5. Convert date columns
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

df["shipping_date"] = pd.to_datetime(
    df["shipping_date"], errors="coerce"
)

# 6. Clean text columns
text_columns = df.select_dtypes(
    include=["object", "string"]
).columns

for col in text_columns:
    df[col] = df[col].str.strip()

# 7. Verify cleaned dataset
print("Cleaned shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

print("\n--- Data Validation ---")

print("Negative actual shipping days:",
      (df["actual_shipping_days"] < 0).sum())

print("Negative scheduled shipping days:",
      (df["scheduled_shipping_days"] < 0).sum())

print("Invalid quantity:",
      (df["order_item_quantity"] <= 0).sum())

print("Negative sales:",
      (df["sales"] < 0).sum())

print("Invalid shipping dates:",
      (df["shipping_date"] < df["order_date"]).sum())

for col in df.columns:
    if "shipping" in col or "shipment" in col:
        print(col)

# Rename shipping columns
df = df.rename(columns={
    "Days for shipping (real)": "actual_shipping_days",
    "Days for shipment (scheduled)": "scheduled_shipping_days"
})

# Calculate shipping delay
df["shipping_delay"] = (
    df["actual_shipping_days"] - df["scheduled_shipping_days"]
)

print(df["shipping_delay"].head())

# Rename shipping columns
df = df.rename(columns={
    "Days for shipping (real)": "actual_shipping_days",
    "Days for shipment (scheduled)": "scheduled_shipping_days"
})

# Calculate shipping delay
df["shipping_delay"] = (
    df["actual_shipping_days"] - df["scheduled_shipping_days"]
)

# Categorize shipping performance
df["shipping_performance"] = np.select(
    [
        df["shipping_delay"] < 0,
        df["shipping_delay"] == 0,
        df["shipping_delay"] > 0
    ],
    ["Early", "On Time", "Late"],
    default="Unknown"
)

print(df["shipping_performance"].value_counts())

for col in df.columns:
    if "date" in col.lower():
        print(col, df[col].dtype)

# Rename date columns
df = df.rename(columns={
    "order date (DateOrders)": "order_date",
    "shipping date (DateOrders)": "shipping_date"
})

# Convert strings into datetime
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

df["shipping_date"] = pd.to_datetime(
    df["shipping_date"], errors="coerce"
)

# Verify conversion
print(df[["order_date", "shipping_date"]].dtypes)

# Check invalid dates
print(df[["order_date", "shipping_date"]].isnull().sum())

# Rename date columns
df = df.rename(columns={
    "order date (DateOrders)": "order_date",
    "shipping date (DateOrders)": "shipping_date"
})

# Convert date columns
df["order_date"] = pd.to_datetime(df["order_date"])
df["shipping_date"] = pd.to_datetime(df["shipping_date"])

# Extract date components
df["order_year"] = df["order_date"].dt.year
df["order_month"] = df["order_date"].dt.month
df["order_month_name"] = df["order_date"].dt.month_name()
df["order_quarter"] = df["order_date"].dt.quarter
df["order_weekday"] = df["order_date"].dt.day_name()
df["order_year_month"] = df["order_date"].dt.strftime("%Y-%m")

print(df[["order_date", "order_year", "order_month_name"]].head())

print("Final shape:", df.shape)

print("Missing values:", df.isnull().sum().sum())

print("Duplicate rows:", df.duplicated().sum())

print(df.columns.tolist())

# Export cleaned dataset
df.to_csv("cleaned_supply_chain.csv", index=False)

print("Cleaned dataset exported successfully!")



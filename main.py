import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("data/Sales_April_2019.csv")

# Step 2: Remove missing values
df = df.dropna().copy()

# Step 3: Convert columns to numeric
df["Quantity Ordered"] = pd.to_numeric(
    df["Quantity Ordered"], errors="coerce"
)

df["Price Each"] = pd.to_numeric(
    df["Price Each"], errors="coerce"
)

# Step 4: Remove invalid rows
df = df.dropna(subset=["Quantity Ordered", "Price Each"])

# Step 5: Calculate sales
df["Sales"] = df["Quantity Ordered"] * df["Price Each"]

# Step 6: Display results
print("\nCleaned Dataset:")
print(df.head())

print("\nTotal Sales:")
print("$", round(df["Sales"].sum(), 2))

print("\nFinal Dataset Shape:")
print(df.shape)
# Step 7: Analyze Top Selling Products

top_products = (
    df.groupby("Product")["Quantity Ordered"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Selling Products:")
print(top_products)
import matplotlib.pyplot as plt

# Create bar chart
plt.figure(figsize=(12, 6))

plt.barh(
    top_products.index,
    top_products.values,
    color="skyblue"
)

plt.xlabel("Quantity Sold")
plt.ylabel("Product Name")
plt.title("Top 10 Best Selling Products")

plt.gca().invert_yaxis()

plt.tight_layout()

# Save chart
plt.savefig("top_products.png")

# Display chart
plt.show()
# Step 8: City-wise Sales Analysis

# Extract city and state from address
df["City"] = (
    df["Purchase Address"].str.split(",").str[1].str.strip()
)

df["State"] = (
    df["Purchase Address"].str.split(",").str[2]
    .str.strip().str.split().str[0]
)

df["City"] = df["City"] + " (" + df["State"] + ")"

# Calculate sales by city
city_sales = (
    df.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCity-wise Sales:")
print(city_sales)

# Create chart
plt.figure(figsize=(12, 6))

plt.bar(
    city_sales.index,
    city_sales.values,
    color="mediumseagreen"
)

plt.xlabel("City")
plt.ylabel("Total Sales ($)")
plt.title("City-wise Sales Analysis")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save chart
plt.savefig("city_sales.png")

# Display chart
plt.show()
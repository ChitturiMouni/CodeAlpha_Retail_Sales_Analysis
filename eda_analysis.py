import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "retail_sales.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M")

print("\n--- DATA OVERVIEW ---")
print("Shape:", df.shape)
print("\nData types:\n", df.dtypes)
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nNumerical summary:\n", df.describe().round(2))

# Basic data-quality handling for analysis
clean = df.copy()
clean["Discount"] = clean["Discount"].fillna(clean["Discount"].median())
clean = clean.drop_duplicates()

print("\n--- BUSINESS METRICS ---")
print(f"Total sales: {clean['Sales'].sum():,.2f}")
print(f"Total profit: {clean['Profit'].sum():,.2f}")
print(f"Total orders: {clean['Order_ID'].nunique():,}")
print(f"Average order sales: {clean.groupby('Order_ID')['Sales'].sum().mean():,.2f}")
print("\nSales by category:\n", clean.groupby("Category")["Sales"].sum().sort_values(ascending=False))
print("\nProfit by region:\n", clean.groupby("Region")["Profit"].sum().sort_values(ascending=False))
print("\nTop 10 products:\n", clean.groupby("Product")["Sales"].sum().nlargest(10))

sns.set_theme()
fig, ax = plt.subplots(figsize=(11, 5))
monthly = clean.set_index("Order_Date").resample("MS")["Sales"].sum()
monthly.plot(ax=ax, marker="o")
ax.set(title="Monthly Sales Trend", xlabel="Month", ylabel="Sales")
fig.tight_layout(); fig.savefig(OUT / "monthly_sales_trend.png", dpi=160); plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 5))
sns.barplot(data=clean, x="Category", y="Sales", estimator=sum, errorbar=None, ax=ax)
ax.set(title="Total Sales by Category", xlabel="Category", ylabel="Sales")
fig.tight_layout(); fig.savefig(OUT / "sales_by_category.png", dpi=160); plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 5))
sns.barplot(data=clean, x="Region", y="Profit", estimator=sum, errorbar=None, ax=ax)
ax.set(title="Total Profit by Region", xlabel="Region", ylabel="Profit")
fig.tight_layout(); fig.savefig(OUT / "profit_by_region.png", dpi=160); plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 5))
sns.scatterplot(data=clean, x="Sales", y="Profit", hue="Category", alpha=.7, ax=ax)
ax.set(title="Sales vs Profit", xlabel="Sales", ylabel="Profit")
fig.tight_layout(); fig.savefig(OUT / "sales_vs_profit.png", dpi=160); plt.close(fig)

clean.to_csv(OUT / "cleaned_retail_sales.csv", index=False)
print(f"\nAnalysis complete. Charts and cleaned data saved in: {OUT}")

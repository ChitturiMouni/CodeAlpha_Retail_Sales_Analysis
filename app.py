import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Retail Sales Analysis", page_icon="📊", layout="wide")
st.title("📊 Retail Sales Analysis Dashboard")
st.caption("CodeAlpha Internship | Exploratory Data Analysis + Data Visualization")
st.info("This project includes a generated sample retail dataset for demonstration. Replace data/retail_sales.csv with your own dataset to analyze real business data.")

@st.cache_data
def load_data():
    path = Path("data/retail_sales.csv")
    data = pd.read_csv(path, parse_dates=["Order_Date"])
    return data

df = load_data()
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

st.sidebar.header("Filter data")
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
date_range = st.sidebar.date_input("Order date range", [df["Order_Date"].min().date(), df["Order_Date"].max().date()])

filtered = df[df["Region"].isin(regions) & df["Category"].isin(categories)].copy()
if len(date_range) == 2:
    filtered = filtered[(filtered["Order_Date"].dt.date >= date_range[0]) & (filtered["Order_Date"].dt.date <= date_range[1])]

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
orders = filtered["Order_ID"].nunique()
avg_order = total_sales / orders if orders else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Total Sales", f"₹{total_sales:,.2f}")
c2.metric("Total Profit", f"₹{total_profit:,.2f}")
c3.metric("Orders", f"{orders:,}")
c4.metric("Average Sales / Order", f"₹{avg_order:,.2f}")

st.subheader("Sales overview")
monthly = filtered.set_index("Order_Date").resample("MS")["Sales"].sum().reset_index()
monthly["Month"] = monthly["Order_Date"].dt.strftime("%b %Y")
fig = px.line(monthly, x="Month", y="Sales", markers=True, title="Monthly Sales Trend")
st.plotly_chart(fig, width="stretch")

left, right = st.columns(2)
with left:
    category_sales = filtered.groupby("Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    st.plotly_chart(px.bar(category_sales, x="Category", y="Sales", color="Category", title="Sales by Category"), width="stretch")
with right:
    region_profit = filtered.groupby("Region", as_index=False)["Profit"].sum().sort_values("Profit", ascending=False)
    st.plotly_chart(px.bar(region_profit, x="Region", y="Profit", color="Region", title="Profit by Region"), width="stretch")

left, right = st.columns(2)
with left:
    st.plotly_chart(px.pie(filtered, names="Category", values="Sales", title="Sales Share by Category", hole=.35), width="stretch")
with right:
    st.plotly_chart(px.scatter(filtered, x="Sales", y="Profit", color="Category", size="Quantity", hover_data=["Product","Region"], title="Sales vs Profit"), width="stretch")

st.subheader("Exploratory data analysis")
a,b = st.columns(2)
with a:
    st.write("**Dataset shape**", filtered.shape)
    st.write("**Data types**")
    st.dataframe(filtered.dtypes.astype(str).rename("Data Type"))
with b:
    st.write("**Missing values**")
    st.dataframe(filtered.isna().sum().rename("Missing Count"))
    st.write("**Summary statistics**")
    st.dataframe(filtered[["Quantity","Unit_Price","Discount","Sales","Profit"]].describe().round(2))

st.subheader("Top products by sales")
top_products = filtered.groupby("Product", as_index=False)["Sales"].sum().nlargest(10, "Sales")
st.dataframe(top_products, width="stretch", hide_index=True)

st.subheader("Filtered data")
st.dataframe(filtered, width="stretch", hide_index=True)
st.download_button("Download filtered data as CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_retail_sales.csv", "text/csv")

# CodeAlpha Project: Retail Sales Data Analysis

## Tasks covered
- **Task 2: Exploratory Data Analysis (EDA)** — inspect structure, data types, missing values, duplicates, summary statistics, trends, and potential anomalies.
- **Task 3: Data Visualization** — communicate findings through monthly trends, category comparisons, regional profit, and sales-versus-profit charts.

## Dataset
`data/retail_sales.csv` is a generated sample dataset created for this project. It is suitable for demonstrating the workflow, but it is **not real company/customer data**. Replace it with an approved real dataset before making claims about an actual business.

Columns: Order_ID, Order_Date, Region, Category, Sub_Category, Product, Quantity, Unit_Price, Discount, Sales, Profit.

## Setup
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended).
4. Install packages:

```bash
pip install -r requirements.txt
```

## Run the EDA script

```bash
python eda_analysis.py
```

The script prints data-quality checks and business summaries, then saves charts and cleaned data in `outputs/`.

## Run the interactive dashboard

```bash
streamlit run app.py
```

Open the local URL shown in your terminal. Use the sidebar filters to explore the data and download filtered records.

## Suggested project questions
1. How do sales change month by month?
2. Which product category contributes the most sales?
3. Which region generates the highest profit?
4. Which products have the highest total sales?
5. Is there a visible relationship between sales and profit?
6. Are there missing values or duplicate records that need attention?

## Important interpretation note
The included sample data is randomly generated for demonstration. Any patterns and findings are illustrative only and should not be represented as real market or company insights.

## Suggested GitHub repository name
`CodeAlpha_Retail_Sales_Analysis`

## Suggested LinkedIn project description
Completed a Retail Sales Data Analysis project as part of the CodeAlpha Data Analytics Internship. Performed exploratory data analysis using Python, Pandas and NumPy, checked data quality, summarized sales and profit metrics, and developed an interactive Streamlit dashboard with Plotly visualizations. The included dataset is generated sample data for demonstration.

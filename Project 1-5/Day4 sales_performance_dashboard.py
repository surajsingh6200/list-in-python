from pathlib import Path

import pandas as pd


POSSIBLE_DATASET_PATHS = [
    Path("Sample - Superstore.csv"),
    Path("sample_superstore.csv"),
    Path("superstore.csv"),
    Path("Superstore.csv"),
]
SAMPLE_DATASET_PATH = Path("sample_superstore_sales.csv")


SAMPLE_SALES = [
    {
        "Order ID": "CA-2023-100001",
        "Order Date": "2023-01-12",
        "Region": "East",
        "Category": "Technology",
        "Sub-Category": "Phones",
        "Segment": "Consumer",
        "Sales": 950.00,
        "Profit": 210.00,
    },
    {
        "Order ID": "CA-2023-100002",
        "Order Date": "2023-01-25",
        "Region": "East",
        "Category": "Office Supplies",
        "Sub-Category": "Binders",
        "Segment": "Corporate",
        "Sales": 320.00,
        "Profit": -35.00,
    },
    {
        "Order ID": "CA-2023-100003",
        "Order Date": "2023-02-08",
        "Region": "West",
        "Category": "Furniture",
        "Sub-Category": "Chairs",
        "Segment": "Consumer",
        "Sales": 620.00,
        "Profit": 84.00,
    },
    {
        "Order ID": "CA-2023-100004",
        "Order Date": "2023-02-19",
        "Region": "South",
        "Category": "Technology",
        "Sub-Category": "Accessories",
        "Segment": "Home Office",
        "Sales": 280.00,
        "Profit": 70.00,
    },
    {
        "Order ID": "CA-2023-100005",
        "Order Date": "2023-03-04",
        "Region": "Central",
        "Category": "Furniture",
        "Sub-Category": "Tables",
        "Segment": "Corporate",
        "Sales": 1150.00,
        "Profit": -185.00,
    },
    {
        "Order ID": "CA-2023-100006",
        "Order Date": "2023-03-28",
        "Region": "West",
        "Category": "Office Supplies",
        "Sub-Category": "Paper",
        "Segment": "Consumer",
        "Sales": 130.00,
        "Profit": 32.00,
    },
    {
        "Order ID": "CA-2023-100007",
        "Order Date": "2023-04-09",
        "Region": "East",
        "Category": "Furniture",
        "Sub-Category": "Chairs",
        "Segment": "Corporate",
        "Sales": 870.00,
        "Profit": 130.00,
    },
    {
        "Order ID": "CA-2023-100008",
        "Order Date": "2023-04-23",
        "Region": "South",
        "Category": "Office Supplies",
        "Sub-Category": "Storage",
        "Segment": "Consumer",
        "Sales": 430.00,
        "Profit": 55.00,
    },
    {
        "Order ID": "CA-2023-100009",
        "Order Date": "2023-05-11",
        "Region": "Central",
        "Category": "Technology",
        "Sub-Category": "Machines",
        "Segment": "Home Office",
        "Sales": 1700.00,
        "Profit": -260.00,
    },
    {
        "Order ID": "CA-2023-100010",
        "Order Date": "2023-05-21",
        "Region": "West",
        "Category": "Technology",
        "Sub-Category": "Phones",
        "Segment": "Corporate",
        "Sales": 1250.00,
        "Profit": 315.00,
    },
    {
        "Order ID": "CA-2023-100011",
        "Order Date": "2023-06-14",
        "Region": "South",
        "Category": "Furniture",
        "Sub-Category": "Bookcases",
        "Segment": "Corporate",
        "Sales": 760.00,
        "Profit": -95.00,
    },
    {
        "Order ID": "CA-2023-100012",
        "Order Date": "2023-06-29",
        "Region": "Central",
        "Category": "Office Supplies",
        "Sub-Category": "Appliances",
        "Segment": "Consumer",
        "Sales": 540.00,
        "Profit": 110.00,
    },
    {
        "Order ID": "CA-2023-100013",
        "Order Date": "2023-07-06",
        "Region": "East",
        "Category": "Technology",
        "Sub-Category": "Copiers",
        "Segment": "Home Office",
        "Sales": 2100.00,
        "Profit": 650.00,
    },
    {
        "Order ID": "CA-2023-100014",
        "Order Date": "2023-08-18",
        "Region": "West",
        "Category": "Furniture",
        "Sub-Category": "Tables",
        "Segment": "Home Office",
        "Sales": 980.00,
        "Profit": -120.00,
    },
    {
        "Order ID": "CA-2023-100015",
        "Order Date": "2023-09-03",
        "Region": "South",
        "Category": "Technology",
        "Sub-Category": "Phones",
        "Segment": "Consumer",
        "Sales": 890.00,
        "Profit": 205.00,
    },
    {
        "Order ID": "CA-2023-100016",
        "Order Date": "2023-10-15",
        "Region": "Central",
        "Category": "Furniture",
        "Sub-Category": "Chairs",
        "Segment": "Corporate",
        "Sales": 690.00,
        "Profit": 74.00,
    },
    {
        "Order ID": "CA-2023-100017",
        "Order Date": "2023-11-07",
        "Region": "East",
        "Category": "Office Supplies",
        "Sub-Category": "Paper",
        "Segment": "Consumer",
        "Sales": 210.00,
        "Profit": 48.00,
    },
    {
        "Order ID": "CA-2023-100018",
        "Order Date": "2023-12-02",
        "Region": "West",
        "Category": "Office Supplies",
        "Sub-Category": "Binders",
        "Segment": "Corporate",
        "Sales": 360.00,
        "Profit": -42.00,
    },
]


def print_section(title):
    print(f"\n{title}")
    print("-" * len(title))


def create_sample_dataset():
    pd.DataFrame(SAMPLE_SALES).to_csv(SAMPLE_DATASET_PATH, index=False)
    return SAMPLE_DATASET_PATH


def get_dataset_path():
    for path in POSSIBLE_DATASET_PATHS:
        if path.exists():
            return path

    print("Superstore CSV not found, so a small sample dataset is being used.")
    print("To use Kaggle data, place the real file in this folder.")
    print("Accepted names: Sample - Superstore.csv, sample_superstore.csv, superstore.csv")
    return create_sample_dataset()


dataset_path = get_dataset_path()
sales = pd.read_csv(dataset_path, encoding="latin1")
sales.columns = sales.columns.str.strip()

required_columns = [
    "Order Date",
    "Region",
    "Category",
    "Sub-Category",
    "Segment",
    "Sales",
    "Profit",
]
missing_columns = [column for column in required_columns if column not in sales.columns]

if missing_columns:
    raise ValueError(f"Missing required columns: {missing_columns}")

sales["Order Date"] = pd.to_datetime(sales["Order Date"], errors="coerce")
sales["Sales"] = pd.to_numeric(sales["Sales"], errors="coerce")
sales["Profit"] = pd.to_numeric(sales["Profit"], errors="coerce")

print_section("Dataset Loaded")
print(f"File used: {dataset_path}")
print(f"Rows and columns: {sales.shape}")

print_section("First 5 Rows")
print(sales.head())

print_section("Null Values")
print(sales[required_columns].isnull().sum())

sales = sales.dropna(subset=required_columns)

# New computed column: profit margin percentage.
sales["Profit Margin %"] = sales.apply(
    lambda row: 0 if row["Sales"] == 0 else (row["Profit"] / row["Sales"]) * 100,
    axis=1,
)

print_section("Total Sales and Profit by Region and Category")
region_category_summary = (
    sales.groupby(["Region", "Category"])
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Average_Sales=("Sales", "mean"),
        Orders=("Sales", "count"),
    )
    .sort_values(["Region", "Total_Sales"], ascending=[True, False])
)
print(region_category_summary.round(2))

print_section("Top 3 Performing Sub-Categories in Each Region")
subcategory_sales = (
    sales.groupby(["Region", "Sub-Category"], as_index=False)
    .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
)
top_subcategories = (
    subcategory_sales.sort_values(["Region", "Sales"], ascending=[True, False])
    .groupby("Region")
    .head(3)
    .reset_index(drop=True)
)
print(top_subcategories.round(2))

print_section("Profit Margin % Sample")
print(
    sales[
        ["Region", "Category", "Sub-Category", "Sales", "Profit", "Profit Margin %"]
    ]
    .head(10)
    .round(2)
)

print_section("Pivot Table: Average Sales by Region and Segment")
average_sales_pivot = pd.pivot_table(
    sales,
    values="Sales",
    index="Region",
    columns="Segment",
    aggfunc="mean",
    fill_value=0,
)
print(average_sales_pivot.round(2))

print_section("Months With Negative Total Profit")
monthly_profit = (
    sales.set_index("Order Date")
    .resample("ME")
    .agg(Total_Sales=("Sales", "sum"), Total_Profit=("Profit", "sum"))
)
negative_profit_months = monthly_profit[monthly_profit["Total_Profit"] < 0]
print(negative_profit_months.round(2))

print_section("Bonus: Quarterly Sales Trends")
quarterly_sales = (
    sales.set_index("Order Date")
    .resample("QE")
    .agg(Total_Sales=("Sales", "sum"), Total_Profit=("Profit", "sum"))
)
print(quarterly_sales.round(2))

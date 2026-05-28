from pathlib import Path

import pandas as pd


REAL_DATASET_FILES = {
    "orders": Path("olist_orders_dataset.csv"),
    "customers": Path("olist_customers_dataset.csv"),
    "order_items": Path("olist_order_items_dataset.csv"),
    "products": Path("olist_products_dataset.csv"),
}

SAMPLE_DATASET_FILES = {
    "orders": Path("sample_olist_orders.csv"),
    "customers": Path("sample_olist_customers.csv"),
    "order_items": Path("sample_olist_order_items.csv"),
    "products": Path("sample_olist_products.csv"),
}


SAMPLE_CUSTOMERS = [
    {
        "customer_id": "cust_001",
        "customer_unique_id": "unique_001",
        "customer_city": "mumbai",
        "customer_state": "MH",
    },
    {
        "customer_id": "cust_002",
        "customer_unique_id": "unique_002",
        "customer_city": "delhi",
        "customer_state": "DL",
    },
    {
        "customer_id": "cust_003",
        "customer_unique_id": "unique_001",
        "customer_city": "mumbai",
        "customer_state": "MH",
    },
    {
        "customer_id": "cust_004",
        "customer_unique_id": "unique_003",
        "customer_city": "bengaluru",
        "customer_state": "KA",
    },
    {
        "customer_id": "cust_005",
        "customer_unique_id": "unique_004",
        "customer_city": "chennai",
        "customer_state": "TN",
    },
]

SAMPLE_ORDERS = [
    {
        "order_id": "order_001",
        "customer_id": "cust_001",
        "order_status": "delivered",
        "order_purchase_timestamp": "2023-01-05 10:15:00",
        "order_delivered_customer_date": "2023-01-10 14:20:00",
    },
    {
        "order_id": "order_002",
        "customer_id": "cust_002",
        "order_status": "delivered",
        "order_purchase_timestamp": "2023-01-18 16:45:00",
        "order_delivered_customer_date": "2023-01-31 09:00:00",
    },
    {
        "order_id": "order_003",
        "customer_id": "cust_003",
        "order_status": "delivered",
        "order_purchase_timestamp": "2023-02-02 08:30:00",
        "order_delivered_customer_date": "2023-02-08 12:00:00",
    },
    {
        "order_id": "order_004",
        "customer_id": "cust_004",
        "order_status": "delivered",
        "order_purchase_timestamp": "2023-02-17 19:10:00",
        "order_delivered_customer_date": "2023-03-08 11:30:00",
    },
    {
        "order_id": "order_005",
        "customer_id": "cust_005",
        "order_status": "shipped",
        "order_purchase_timestamp": "2023-03-12 13:05:00",
        "order_delivered_customer_date": None,
    },
    {
        "order_id": "order_006",
        "customer_id": "cust_002",
        "order_status": "delivered",
        "order_purchase_timestamp": "2023-03-25 20:40:00",
        "order_delivered_customer_date": "2023-04-02 17:10:00",
    },
]

SAMPLE_ORDER_ITEMS = [
    {"order_id": "order_001", "order_item_id": 1, "product_id": "prod_001", "price": 899.0, "freight_value": 60.0},
    {"order_id": "order_001", "order_item_id": 2, "product_id": "prod_002", "price": 299.0, "freight_value": 35.0},
    {"order_id": "order_002", "order_item_id": 1, "product_id": "prod_003", "price": 1499.0, "freight_value": 120.0},
    {"order_id": "order_003", "order_item_id": 1, "product_id": "prod_004", "price": 450.0, "freight_value": 45.0},
    {"order_id": "order_004", "order_item_id": 1, "product_id": "prod_001", "price": 899.0, "freight_value": 80.0},
    {"order_id": "order_005", "order_item_id": 1, "product_id": "prod_005", "price": 1199.0, "freight_value": 110.0},
    {"order_id": "order_006", "order_item_id": 1, "product_id": "prod_002", "price": 299.0, "freight_value": 30.0},
]

SAMPLE_PRODUCTS = [
    {
        "product_id": "prod_001",
        "product_category_name": "electronics",
        "product_weight_g": 450,
        "jan_sales": 899.0,
        "feb_sales": 899.0,
        "mar_sales": 0.0,
    },
    {
        "product_id": "prod_002",
        "product_category_name": "home_decor",
        "product_weight_g": 300,
        "jan_sales": 299.0,
        "feb_sales": 0.0,
        "mar_sales": 299.0,
    },
    {
        "product_id": "prod_003",
        "product_category_name": "computers",
        "product_weight_g": 1200,
        "jan_sales": 1499.0,
        "feb_sales": 0.0,
        "mar_sales": 0.0,
    },
    {
        "product_id": "prod_004",
        "product_category_name": "books",
        "product_weight_g": 250,
        "jan_sales": 0.0,
        "feb_sales": 450.0,
        "mar_sales": 0.0,
    },
    {
        "product_id": "prod_005",
        "product_category_name": "fashion_accessories",
        "product_weight_g": 150,
        "jan_sales": 0.0,
        "feb_sales": 0.0,
        "mar_sales": 1199.0,
    },
]


def print_section(title):
    print(f"\n{title}")
    print("-" * len(title))


def create_sample_datasets():
    pd.DataFrame(SAMPLE_ORDERS).to_csv(SAMPLE_DATASET_FILES["orders"], index=False)
    pd.DataFrame(SAMPLE_CUSTOMERS).to_csv(SAMPLE_DATASET_FILES["customers"], index=False)
    pd.DataFrame(SAMPLE_ORDER_ITEMS).to_csv(SAMPLE_DATASET_FILES["order_items"], index=False)
    pd.DataFrame(SAMPLE_PRODUCTS).to_csv(SAMPLE_DATASET_FILES["products"], index=False)


def get_dataset_files():
    if all(path.exists() for path in REAL_DATASET_FILES.values()):
        return REAL_DATASET_FILES

    print("Olist Kaggle CSV files not found, so sample datasets are being used.")
    print("To use real data, place these files in this folder:")
    for path in REAL_DATASET_FILES.values():
        print(f"- {path}")
    create_sample_datasets()
    return SAMPLE_DATASET_FILES


dataset_files = get_dataset_files()

orders = pd.read_csv(dataset_files["orders"])
customers = pd.read_csv(dataset_files["customers"])
order_items = pd.read_csv(dataset_files["order_items"])
products = pd.read_csv(dataset_files["products"])

orders.columns = orders.columns.str.strip()
customers.columns = customers.columns.str.strip()
order_items.columns = order_items.columns.str.strip()
products.columns = products.columns.str.strip()

print_section("Tables Loaded")
print(f"Orders: {orders.shape}")
print(f"Customers: {customers.shape}")
print(f"Order Items: {order_items.shape}")
print(f"Products: {products.shape}")

# Inner joins keep only matching records across all tables.
master = (
    orders.merge(customers, on="customer_id", how="inner")
    .merge(order_items, on="order_id", how="inner")
    .merge(products, on="product_id", how="inner")
)

master["revenue"] = master["price"] + master["freight_value"]
master["order_purchase_timestamp"] = master["order_purchase_timestamp"].astype(str)
master["order_date"] = pd.to_datetime(master["order_purchase_timestamp"], errors="coerce")
master["order_year_str"] = master["order_purchase_timestamp"].str.slice(0, 4)
master["order_month_str"] = master["order_purchase_timestamp"].str.slice(5, 7)
master["order_year"] = master["order_date"].dt.year
master["order_month"] = master["order_date"].dt.month

print_section("Master DataFrame")
print(master.head())
print(f"Master rows and columns: {master.shape}")

print_section("Total Revenue Per Customer")
customer_revenue = (
    master.groupby(["customer_unique_id", "customer_city"], as_index=False)
    .agg(total_revenue=("revenue", "sum"), total_orders=("order_id", "nunique"))
    .sort_values("total_revenue", ascending=False)
)
print(customer_revenue.round(2))

print_section("Customers Who Never Placed a Second Order")
order_counts = (
    orders.merge(customers, on="customer_id", how="left")
    .groupby("customer_unique_id", as_index=False)
    .agg(order_count=("order_id", "nunique"))
)
all_customers = customers[["customer_unique_id", "customer_city"]].drop_duplicates()
second_order_customers = order_counts[order_counts["order_count"] >= 2][
    ["customer_unique_id"]
]
customers_without_second_order = all_customers.merge(
    second_order_customers,
    on="customer_unique_id",
    how="left",
    indicator=True,
)
customers_without_second_order = customers_without_second_order[
    customers_without_second_order["_merge"] == "left_only"
].drop(columns="_merge")
print(customers_without_second_order)

print_section("Melt: Monthly Product Sales Wide to Long")
monthly_sales_columns = [column for column in products.columns if column.endswith("_sales")]
monthly_sales_long = products.melt(
    id_vars=["product_id", "product_category_name"],
    value_vars=monthly_sales_columns,
    var_name="month",
    value_name="sales",
)
monthly_sales_long["month"] = monthly_sales_long["month"].str.replace("_sales", "", regex=False)
print(monthly_sales_long.head(15))

print_section("Pivot: Product Category Sales by Month")
category_month_pivot = monthly_sales_long.pivot_table(
    values="sales",
    index="product_category_name",
    columns="month",
    aggfunc="sum",
    fill_value=0,
)
print(category_month_pivot)

print_section("Concat: Delivered and Open Orders")
delivered_orders = orders[orders["order_status"].str.lower() == "delivered"]
open_orders = orders[orders["order_status"].str.lower() != "delivered"]
combined_orders = pd.concat(
    [delivered_orders.assign(order_bucket="delivered"), open_orders.assign(order_bucket="open")],
    ignore_index=True,
)
print(combined_orders[["order_id", "order_status", "order_bucket"]])

print_section("Multi-Index Revenue by City and Category")
city_category_revenue = (
    master.groupby(["customer_city", "product_category_name"])
    .agg(total_revenue=("revenue", "sum"), orders=("order_id", "nunique"))
    .sort_index()
)
print(city_category_revenue.round(2))

print_section("Order Year and Month Extracted")
print(
    master[
        [
            "order_id",
            "order_purchase_timestamp",
            "order_year_str",
            "order_month_str",
            "order_year",
            "order_month",
        ]
    ].drop_duplicates()
)

print_section("Bonus: Average Delivery Time and Slowest Cities")
delivery_master = orders.merge(customers, on="customer_id", how="left")
delivery_master["order_date"] = pd.to_datetime(
    delivery_master["order_purchase_timestamp"], errors="coerce"
)
delivery_master["delivered_date"] = pd.to_datetime(
    delivery_master["order_delivered_customer_date"], errors="coerce"
)
delivery_master["delivery_days"] = (
    delivery_master["delivered_date"] - delivery_master["order_date"]
).dt.days
delivered_only = delivery_master.dropna(subset=["delivery_days"])

city_delivery_time = (
    delivered_only.groupby("customer_city", as_index=False)
    .agg(
        average_delivery_days=("delivery_days", "mean"),
        delivered_orders=("order_id", "count"),
    )
    .sort_values("average_delivery_days", ascending=False)
)
print(city_delivery_time.round(2))

import pandas as pd
import os
import streamlit as st

# Relative dataset path resolve
DATASET_DIR = os.path.join(os.path.dirname(__file__), "dataset")

@st.cache_data
def load_raw_csv(filename: str) -> pd.DataFrame:
    """Loads a raw CSV file from the dataset directory."""
    path = os.path.join(DATASET_DIR, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Dataset file not found: {path}")
    return pd.read_csv(path)

@st.cache_data
def load_dataset_metadata() -> dict:
    """Gets basic metadata (shape, columns, memory) of raw datasets for the inspector."""
    filenames = {
        "Customers": "olist_customers_dataset.csv",
        "Orders": "olist_orders_dataset.csv",
        "Order Items": "olist_order_items_dataset.csv",
        "Order Payments": "olist_order_payments_dataset.csv",
        "Order Reviews": "olist_order_reviews_dataset.csv",
        "Products": "olist_products_dataset.csv",
        "Sellers": "olist_sellers_dataset.csv",
        "Category Translation": "product_category_name_translation.csv"
    }
    
    metadata = {}
    for key, name in filenames.items():
        try:
            path = os.path.join(DATASET_DIR, name)
            row_count = sum(1 for line in open(path, encoding='utf-8', errors='ignore')) - 1
            df_sample = pd.read_csv(path, nrows=5)
            metadata[key] = {
                "file_name": name,
                "total_records": row_count,
                "columns": list(df_sample.columns),
                "data_types": df_sample.dtypes.astype(str).to_dict()
            }
        except Exception as e:
            metadata[key] = {"error": str(e)}
    return metadata

@st.cache_data
def load_merged_data() -> pd.DataFrame:
    """Loads, merges, and cleans Olist datasets for the main dashboard."""
    # 1. Load dataframes
    df_orders = load_raw_csv("olist_orders_dataset.csv")
    df_items = load_raw_csv("olist_order_items_dataset.csv")
    
    # Currency Conversion: Convert BRL to INR (1 BRL = ₹ 19.00)
    df_items['price'] = df_items['price'] * 19.00
    df_items['freight_value'] = df_items['freight_value'] * 19.00
    
    df_products = load_raw_csv("olist_products_dataset.csv")
    df_translations = load_raw_csv("product_category_name_translation.csv")
    df_customers = load_raw_csv("olist_customers_dataset.csv")
    df_reviews = load_raw_csv("olist_order_reviews_dataset.csv")
    
    # 2. Handle missing reviews explicitly: drop rows with missing review_score
    df_reviews = df_reviews.dropna(subset=['review_score'])
    
    # Parse date columns in orders (missing approved or carrier dates are kept as NaT/Null)
    date_cols = [
        'order_purchase_timestamp', 
        'order_approved_at', 
        'order_delivered_carrier_date', 
        'order_delivered_customer_date', 
        'order_estimated_delivery_date'
    ]
    for col in date_cols:
        df_orders[col] = pd.to_datetime(df_orders[col], errors='coerce')
        
    # 3. Compute delivery days
    # Missing delivery customer dates result in NaT/Null delivery_days.
    # These are kept for general order tracking but excluded during delivery-time calculations/charts.
    df_orders['delivery_days'] = (df_orders['order_delivered_customer_date'] - df_orders['order_purchase_timestamp']).dt.days
    
    # 4. Aggregate reviews to mean review_score per order to prevent row duplication
    df_reviews_unique = df_reviews.groupby('order_id')['review_score'].mean().reset_index()
    
    # 5. Join datasets
    # Merge order items with orders
    merged = df_items.merge(df_orders, on='order_id', how='left')
    
    # Merge products
    merged = merged.merge(df_products, on='product_id', how='left')
    
    # Merge category translations
    merged = merged.merge(df_translations, on='product_category_name', how='left')
    
    # Explicit missing value handling for product category translation:
    # If product_category_name_english is null, fallback to product_category_name.
    # If both are null (missing product info), set to "Other".
    merged['category'] = merged['product_category_name_english'].fillna(
        merged['product_category_name']
    ).fillna('Other').str.replace('_', ' ').str.title()
    
    # Merge customers
    merged = merged.merge(df_customers, on='customer_id', how='left')
    
    # Merge aggregated reviews (orders without reviews will have NaN, which we drop in calculations)
    merged = merged.merge(df_reviews_unique, on='order_id', how='left')
    
    # Keep only essential columns to optimize memory and speed
    cols_to_keep = [
        'order_id', 'price', 'freight_value', 
        'order_status', 'order_purchase_timestamp', 'delivery_days',
        'category', 'customer_state', 'review_score'
    ]
    merged = merged[[c for c in cols_to_keep if c in merged.columns]]
    
    return merged

@st.cache_data
def load_payments_data() -> pd.DataFrame:
    """Loads and returns order payments dataset."""
    df_payments = load_raw_csv("olist_order_payments_dataset.csv")
    # Currency Conversion: Convert BRL to INR (1 BRL = ₹ 19.00)
    df_payments['payment_value'] = df_payments['payment_value'] * 19.00
    return df_payments

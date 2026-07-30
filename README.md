# 📊 Olist E-Commerce Interactive Business Dashboard

A premium, high-performance interactive business dashboard built with Python, Streamlit, Pandas, Matplotlib, and Seaborn. The application visualizes and analyzes Brazilian e-commerce data from Olist, providing key business insights, trend analysis, correlation matrix heatmaps, and dataset inspection capabilities.

---

## 🌟 Features

### 1. Business Analytics Tab
*   **Key Performance Indicators (KPIs):** Real-time display of Total Records, Total Revenue, Average Rating, and Total Categories.
*   **Monthly Sales Volume & Revenue Trend:** A dual-axis timeline chart highlighting monthly revenue (INR) alongside total orders.
*   **Top Product Categories:** A horizontal bar chart visualizing the top 10 generating categories by revenue.
*   **Order Payment Method Distribution:** A donut chart showing payment method shares by absolute monetary value.
*   **Frequency Distribution Analysis:** Interactive histograms for analyzing Review Rating Scores, Order Delivery Time (capped at 45 days), and Product Prices.
*   **Correlation Matrix Heatmap:** Heatmap highlighting relationships between Price, Freight Value, review rating, and delivery days.
*   **AI-Driven Insights Card:** Highlights data facts (e.g., regional concentrations, payment preferences, currency metrics) dynamically.

### 2. Dataset Inspector Tab
*   Examine database metadata and schema fields across all constituent datasets (e.g., Customers, Orders, Payments, Reviews).
*   High-fidelity, 10-row dataset preview tables.
*   Null value/missing data distribution percentage calculator.

### 3. Filtered Dataset Tab
*   Table-level exploration of customized slices of the merged dataset.
*   Interactive export button to download the filtered dataset as a CSV file.

---

## 📁 Project Structure

```text
├── .streamlit/
│   └── config.toml           # App layout styling configuration & custom color theme
├── dataset/                  # Source CSV files (not tracked on Git by default)
│   ├── olist_customers_dataset.csv
│   ├── olist_orders_dataset.csv
│   ├── olist_order_items_dataset.csv
│   ├── olist_order_payments_dataset.csv
│   ├── olist_order_reviews_dataset.csv
│   ├── olist_products_dataset.csv
│   ├── olist_sellers_dataset.csv
│   └── product_category_name_translation.csv
├── app.py                    # Main Streamlit dashboard application UI & layouts
├── data_loader.py            # Data parsing, merging, cleaning, and custom cache logic
├── requirements.txt          # Package dependencies listing
└── README.md                 # Project documentation (this file)
```

---

## ⚙️ Setup and Installation

### Prerequisites
*   Python 3.8 or higher installed on your system.
*   Olist raw dataset CSV files placed inside the `dataset/` directory.

### 1. Clone the Repository
```bash
git clone <repository-url>
cd business-dashboard
```

### 2. Install Dependencies
Install the required packages using pip:
```bash
pip install -r requirements.txt
```

### 3. Run the Dashboard
Launch the Streamlit app locally:
```bash
streamlit run app.py
```
The app will automatically open in your default browser at `http://localhost:8501`.

---

## 💸 Notes & Calculations
*   **Currency Conversion:** Since the raw dataset utilizes Brazilian Real (BRL), financial parameters (price and freight) are converted to Indian Rupee (INR) at an exchange rate of **1 BRL = ₹19.00** in [data_loader.py](file:///c:/Users/DELL/business%20dashboard/data_loader.py).
*   **Data Cleaning:**
    *   Reviews without a valid score are dropped.
    *   Order delivery days calculations exclude orders that have not yet been delivered (resulting in `NaT` or null).
    *   Product category names are translated to English via the translation map dataset, falling back to original categories or labeled as "Other" where missing.

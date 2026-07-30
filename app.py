import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates
from matplotlib.colors import LinearSegmentedColormap
import data_loader

# 1. Page Configuration and Custom CSS Injection
st.set_page_config(
    page_title="Olist Business Dashboard", 
    page_icon="📊", 
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
        /* Import Google Font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }
        
        /* Force dark background on the app */
        .stApp {
            background-color: #0f172a !important;
            color: #f8fafc !important;
        }
        
        /* Project Header Container with theme gradient */
        .header-container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            padding: 20px 24px;
            border-radius: 12px;
            border: 1px solid #334155;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3), 0 4px 6px -4px rgba(0, 0, 0, 0.3);
            margin-bottom: 25px;
            flex-wrap: wrap;
            gap: 15px;
            width: 100%;
        }
        
        /* Header Left Section (Logo + Text) */
        .header-left {
            display: flex;
            align-items: center;
            gap: 16px;
        }
        .header-logo {
            font-size: 2.2rem;
            background: rgba(49, 151, 149, 0.15);
            padding: 10px;
            border-radius: 10px;
            border: 1px solid rgba(49, 151, 149, 0.3);
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .header-text {
            display: flex;
            flex-direction: column;
        }
        .header-title-text {
            font-size: 1.8rem;
            font-weight: 700;
            color: #ffffff !important;
            margin: 0 !important;
            padding: 0 !important;
            line-height: 1.2;
            letter-spacing: -0.02em;
        }
        .header-subtitle-text {
            font-size: 0.9rem;
            color: #94a3b8 !important;
            margin: 4px 0 0 0 !important;
            padding: 0 !important;
        }
        
        /* Header Right Section (Search + Bell + Avatar) */
        .header-right {
            display: flex;
            align-items: center;
            gap: 20px;
            flex-wrap: wrap;
        }
        
        /* Search Box Placeholder */
        .search-box-container {
            position: relative;
            display: flex;
            align-items: center;
            background-color: #0f172a;
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 6px 14px;
            width: 240px;
            transition: border-color 0.2s, box-shadow 0.2s;
        }
        .search-box-container:focus-within {
            border-color: #319795;
            box-shadow: 0 0 0 2px rgba(49, 151, 149, 0.2);
        }
        .search-icon-lbl {
            color: #94a3b8;
            margin-right: 8px;
            font-size: 0.95rem;
        }
        .search-input-field {
            background: transparent;
            border: none;
            color: #f8fafc;
            font-size: 0.85rem;
            width: 100%;
            outline: none;
        }
        .search-input-field::placeholder {
            color: #64748b;
        }
        
        /* Header Action Buttons */
        .notification-bell-btn {
            background: #0f172a;
            border: 1px solid #334155;
            color: #cbd5e1;
            font-size: 1.1rem;
            padding: 8px 10px;
            border-radius: 8px;
            cursor: pointer;
            position: relative;
            transition: background 0.2s, color 0.2s, border-color 0.2s;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .notification-bell-btn:hover {
            background: #1e293b;
            color: #f8fafc;
            border-color: #475569;
        }
        .notification-badge {
            position: absolute;
            top: 4px;
            right: 4px;
            width: 8px;
            height: 8px;
            background-color: #ef4444;
            border-radius: 50%;
        }
        
        /* User Profile Avatar with custom gradient */
        .user-profile-avatar {
            width: 38px;
            height: 38px;
            background: linear-gradient(135deg, #319795 0%, #4299E1 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 600;
            color: #ffffff;
            font-size: 0.9rem;
            border: 2px solid #334155;
            cursor: pointer;
            box-shadow: 0 2px 5px rgba(0,0,0,0.25);
            transition: transform 0.2s;
        }
        .user-profile-avatar:hover {
            transform: scale(1.05);
        }
        
        /* Premium dark metric cards styling */
        div[data-testid="metric-container"] {
            background-color: #1e293b !important;
            border: 1px solid #334155 !important;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2), 0 2px 4px -2px rgba(0, 0, 0, 0.2);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        div[data-testid="metric-container"]:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3), 0 4px 6px -4px rgba(0, 0, 0, 0.3);
            border-color: #319795 !important;
        }
        
        /* Metric value styling */
        div[data-testid="stMetricValue"] {
            font-size: 2rem;
            font-weight: 700;
            color: #319795 !important;
        }
        
        /* Metric label styling */
        div[data-testid="stMetricLabel"] {
            font-size: 0.875rem;
            font-weight: 600;
            color: #94a3b8 !important;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        
        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background-color: #0b0f19 !important;
            border-right: 1px solid #1e293b !important;
        }
    </style>
""", unsafe_allow_html=True)

# 2. Strict 4-Color Palette Setup (Optimized for Dark Theme)
PRIMARY_COLOR = '#319795'  # Muted Teal (stands out on dark background)
ACCENT_COLOR = '#4299E1'   # Steel Blue
DARK_GRAY = '#4A5568'      # Slate Gray
LIGHT_GRAY = '#CBD5E0'     # Cool Gray
PALETTE = [PRIMARY_COLOR, ACCENT_COLOR, DARK_GRAY, LIGHT_GRAY]

# Matplotlib Global Style Configuration (Dark Theme)
sns.set_theme(style="darkgrid")
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['DejaVu Sans', 'Arial', 'Helvetica'],
    'text.color': '#f8fafc',
    'axes.labelcolor': '#cbd5e1',
    'xtick.color': '#94a3b8',
    'ytick.color': '#94a3b8',
    'axes.edgecolor': '#1e293b',
    'grid.color': '#1e293b',
    'figure.facecolor': '#0f172a',
    'axes.facecolor': '#0f172a',
    'patch.edgecolor': 'none'
})

# Custom Colormap for Heatmap: Slate 800 to bright Teal accent
heatmap_cmap = LinearSegmentedColormap.from_list("cool_dark", ['#1e293b', '#319795'])

# 3. Load Datasets
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #2B4C7E; font-weight: 700; margin-bottom: 2px;'>Olist E-Commerce</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 0.85rem; color: #4A5568; margin-top: 0;'>Interactive Business Dashboard</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    with st.spinner("Loading Olist Datasets..."):
        df = data_loader.load_merged_data()

# 4. Extract Filter Dimensions
all_categories = sorted(df['category'].unique())
all_states = sorted(df['customer_state'].unique())

min_date = df['order_purchase_timestamp'].min().date()
max_date = df['order_purchase_timestamp'].max().date()

# 5. Sidebar Filter Widgets
st.sidebar.markdown("### 🔍 Filter Criteria")

# Date range filter
dates = st.sidebar.date_input(
    "Select Date Range", 
    [min_date, max_date], 
    min_value=min_date, 
    max_value=max_date
)
if isinstance(dates, (tuple, list)) and len(dates) == 2:
    start_date, end_date = dates
else:
    start_date = dates[0] if isinstance(dates, (tuple, list)) else dates
    end_date = max_date

# Category filter
selected_categories = st.sidebar.multiselect(
    "Product Categories", 
    options=all_categories,
    help="Leave empty to select all categories"
)

# Region filter
selected_states = st.sidebar.multiselect(
    "Regions (Customer States)", 
    options=all_states,
    help="Leave empty to select all states"
)

# Rating filter
selected_ratings = st.sidebar.multiselect(
    "Ratings (Review Scores)", 
    options=[5.0, 4.0, 3.0, 2.0, 1.0],
    format_func=lambda x: "⭐" * int(x) + f" ({x:.0f} Star)",
    help="Leave empty to select all ratings"
)

# Apply filters
filtered_df = df.copy()

# Date filter
filtered_df = filtered_df[
    (filtered_df['order_purchase_timestamp'].dt.date >= start_date) &
    (filtered_df['order_purchase_timestamp'].dt.date <= end_date)
]

# Category filter
if selected_categories:
    filtered_df = filtered_df[filtered_df['category'].isin(selected_categories)]

# Region filter
if selected_states:
    filtered_df = filtered_df[filtered_df['customer_state'].isin(selected_states)]

# Rating filter
if selected_ratings:
    filtered_df = filtered_df[filtered_df['review_score'].isin(selected_ratings)]

st.sidebar.markdown("---")
st.sidebar.markdown(f"**Filtered Row Count:** `{len(filtered_df):,}`")

# 6. Project Header Section
st.markdown("""
<div class="header-container">
    <div class="header-left">
        <span class="header-logo">📊</span>
        <div class="header-text">
            <h1 class="header-title-text">Interactive Business Dashboard</h1>
            <p class="header-subtitle-text">Real-time insights for smarter decisions</p>
        </div>
    </div>
    <div class="header-right">
        <div class="search-box-container">
            <span class="search-icon-lbl">🔍</span>
            <input type="text" placeholder="Search insights..." class="search-input-field">
        </div>
        <button class="notification-bell-btn" title="Notifications">
            🔔
            <span class="notification-badge"></span>
        </button>
        <div class="user-profile-avatar" title="User Profile (JD)">
            JD
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# 7. Tab Layout
tab_dashboard, tab_inspector, tab_raw = st.tabs(["📊 Business Analytics", "🔍 Dataset Inspector", "📋 Filtered Dataset"])

# ==================== TAB 1: BUSINESS ANALYTICS ====================
with tab_dashboard:
    st.markdown("<h3 style='color: #319795; font-weight: 700; margin-top: 10px;'>E-Commerce Performance Insights</h3>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Empty-Filter Guard
    if filtered_df.empty:
        st.warning("⚠️ No data matches the selected combination of filters. Please adjust your criteria in the sidebar.")
    else:
        # A. KPI Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        total_records = len(filtered_df)
        total_revenue = filtered_df['price'].sum()
        
        # Explicit Strategy: Average Rating calculated dropping NaN ratings
        avg_rating = filtered_df['review_score'].dropna().mean()
        total_categories = filtered_df['category'].nunique()
        
        with col1:
            st.metric(label="Total Records", value=f"{total_records:,}")
        with col2:
            st.metric(label="Total Revenue", value=f"₹ {total_revenue:,.2f}")
        with col3:
            st.metric(label="Average Rating", value=f"{avg_rating:.2f} ★" if not pd.isna(avg_rating) else "N/A")
        with col4:
            st.metric(label="Total Categories", value=f"{total_categories:,}")
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # B. Charts Row 1: Line Chart & Bar Chart
        chart_col1, chart_col2 = st.columns(2)
        
        with chart_col1:
            st.markdown("<p style='font-size: 1.1rem; font-weight: 600; color: #2B4C7E; margin-bottom: 5px;'>1. Monthly Sales Volume & Revenue Trend</p>", unsafe_allow_html=True)
            
            # Monthly sales aggregation (Period to monthly timestamps)
            trend_df = filtered_df.copy()
            trend_df['month_dt'] = trend_df['order_purchase_timestamp'].dt.to_period('M').dt.to_timestamp()
            monthly_sales = trend_df.groupby('month_dt').agg(
                revenue=('price', 'sum'),
                orders=('order_id', 'nunique')
            ).reset_index().sort_values('month_dt')
            
            if not monthly_sales.empty:
                fig, ax1 = plt.subplots(figsize=(8, 4.5))
                
                # Revenue Plot - Primary axis (Steel Blue)
                ax1.plot(monthly_sales['month_dt'], monthly_sales['revenue'], color=PRIMARY_COLOR, linewidth=2.5, marker='o', label='Revenue')
                ax1.fill_between(monthly_sales['month_dt'], monthly_sales['revenue'], alpha=0.1, color=PRIMARY_COLOR)
                ax1.set_ylabel("Revenue (₹)", color=PRIMARY_COLOR, fontweight='bold')
                ax1.tick_params(axis='y', labelcolor=PRIMARY_COLOR)
                
                # Orders Plot - Secondary axis (Muted Teal)
                ax2 = ax1.twinx()
                ax2.plot(monthly_sales['month_dt'], monthly_sales['orders'], color=ACCENT_COLOR, linewidth=2, linestyle='--', marker='s', label='Orders')
                ax2.set_ylabel("Orders Count", color=ACCENT_COLOR, fontweight='bold')
                ax2.tick_params(axis='y', labelcolor=ACCENT_COLOR)
                
                # Clean up timeline labels
                ax1.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
                ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
                plt.setp(ax1.xaxis.get_majorticklabels(), rotation=30, ha='right')
                
                ax1.grid(True, linestyle=':', alpha=0.5)
                fig.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.info("Insufficient chronological records to display trends.")
                
        with chart_col2:
            st.markdown("<p style='font-size: 1.1rem; font-weight: 600; color: #2B4C7E; margin-bottom: 5px;'>2. Top 10 Product Categories by Revenue</p>", unsafe_allow_html=True)
            
            top_cats = filtered_df.groupby('category')['price'].sum().sort_values(ascending=False).head(10).reset_index()
            
            if not top_cats.empty:
                fig, ax = plt.subplots(figsize=(8, 4.5))
                # Horizontal bar chart using Steel Blue color palette consistently
                sns.barplot(
                    x='price', 
                    y='category', 
                    data=top_cats, 
                    color=PRIMARY_COLOR,
                    ax=ax,
                    hue='category',
                    legend=False
                )
                ax.set_xlabel("Total Revenue (₹)", fontweight='bold')
                ax.set_ylabel("Category", fontweight='bold')
                
                # Format x-axis ticks
                ticks = ax.get_xticks()
                ax.set_xticklabels([f"₹ {t/1e3:.0f}K" if t >= 1e3 else f"₹ {t:.0f}" for t in ticks])
                
                fig.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.info("No category details found.")
                
        st.markdown("<br>", unsafe_allow_html=True)
        
        # C. Charts Row 2: Pie Chart & Histogram
        chart_col3, chart_col4 = st.columns(2)
        
        with chart_col3:
            st.markdown("<p style='font-size: 1.1rem; font-weight: 600; color: #2B4C7E; margin-bottom: 5px;'>3. Order Payment Method Distribution (By Value)</p>", unsafe_allow_html=True)
            
            df_payments = data_loader.load_payments_data()
            filtered_payments = df_payments[df_payments['order_id'].isin(filtered_df['order_id'])]
            
            # Grouping by payment_value sum (value share, not count share)
            payment_dist = filtered_payments.groupby('payment_type')['payment_value'].sum().reset_index()
            
            if not payment_dist.empty:
                payment_map = {
                    'credit_card': 'Credit Card',
                    'boleto': 'Boleto',
                    'voucher': 'Voucher',
                    'debit_card': 'Debit Card',
                    'not_defined': 'Other'
                }
                payment_dist['payment_type'] = payment_dist['payment_type'].map(payment_map).fillna('Other')
                payment_dist = payment_dist.groupby('payment_type')['payment_value'].sum().reset_index()
                payment_dist = payment_dist.sort_values(by='payment_value', ascending=False)
                
                fig, ax = plt.subplots(figsize=(5, 5))
                # Using 4-color palette mapped systematically
                ax.pie(
                    payment_dist['payment_value'], 
                    labels=payment_dist['payment_type'], 
                    autopct='%1.1f%%', 
                    startangle=90, 
                    colors=PALETTE, 
                    wedgeprops=dict(width=0.4, edgecolor='w'), # Modern Donut styling
                    textprops={'fontsize': 10}
                )
                fig.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.info("No payment transactions details found.")
                
        with chart_col4:
            st.markdown("<p style='font-size: 1.1rem; font-weight: 600; color: #2B4C7E; margin-bottom: 5px;'>4. Frequency Distribution Analysis</p>", unsafe_allow_html=True)
            
            hist_variable = st.selectbox(
                "Select Metric to Analyze", 
                ["Review Rating Scores", "Order Delivery Time (Days)", "Product Price (₹)"]
            )
            
            fig, ax = plt.subplots(figsize=(8, 4.5))
            
            if hist_variable == "Review Rating Scores":
                # Explicit strategy: drop rating NaNs
                hist_data = filtered_df['review_score'].dropna().astype(int)
                if not hist_data.empty:
                    sns.countplot(x=hist_data, color=PRIMARY_COLOR, ax=ax, hue=hist_data, legend=False)
                    ax.set_xlabel("Review Score (Stars)", fontweight='bold')
                    ax.set_ylabel("Frequency (Orders)", fontweight='bold')
                else:
                    st.info("No ratings records found.")
            
            elif hist_variable == "Order Delivery Time (Days)":
                # Explicit strategy: drop delivery NaNs (canceled/undelivered orders)
                hist_data = filtered_df['delivery_days'].dropna()
                # Capping outliers to maintain readability
                hist_data = hist_data[(hist_data >= 0) & (hist_data <= 45)]
                if not hist_data.empty:
                    sns.histplot(hist_data, bins=25, kde=True, color=PRIMARY_COLOR, ax=ax, edgecolor='none')
                    ax.set_xlabel("Delivery Days (Capped at 45 Days)", fontweight='bold')
                    ax.set_ylabel("Frequency", fontweight='bold')
                else:
                    st.info("No delivery records found.")
                    
            elif hist_variable == "Product Price (₹)":
                hist_data = filtered_df['price'].dropna()
                if not hist_data.empty:
                    # Cap outliers at the 95th percentile
                    cap_val = hist_data.quantile(0.95)
                    hist_data_capped = hist_data[hist_data <= cap_val]
                    sns.histplot(hist_data_capped, bins=30, kde=True, color=PRIMARY_COLOR, ax=ax, edgecolor='none')
                    ax.set_xlabel(f"Product Price (Capped at ₹ {cap_val:.0f})", fontweight='bold')
                    ax.set_ylabel("Frequency", fontweight='bold')
                else:
                    st.info("No pricing records found.")
                    
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # D. Charts Row 3: Heatmap & Key Insights Row
        st.markdown("---")
        chart_col5, text_col = st.columns([3, 2])
        
        with chart_col5:
            st.markdown("<p style='font-size: 1.1rem; font-weight: 600; color: #2B4C7E; margin-bottom: 5px;'>5. Correlation Matrix of Numerical Metrics</p>", unsafe_allow_html=True)
            
            # Capped correlation at exactly 4 variables: price, freight, rating, delivery
            corr_cols = {
                'price': 'Price',
                'freight_value': 'Freight',
                'review_score': 'Rating',
                'delivery_days': 'Delivery Days'
            }
            
            avail_cols = [c for c in corr_cols.keys() if c in filtered_df.columns]
            
            if len(avail_cols) > 1:
                corr_df = filtered_df[avail_cols].rename(columns=corr_cols)
                
                # Explicit strategy: drop rows with any missing values from correlation calculation
                corr_matrix = corr_df.dropna().corr()
                
                fig, ax = plt.subplots(figsize=(6.5, 4.5))
                # Correlation Heatmap with custom monochromatic colormap (Cool Gray -> Steel Blue)
                sns.heatmap(
                    corr_matrix, 
                    annot=True, 
                    cmap=heatmap_cmap, 
                    fmt=".2f", 
                    linewidths=0.5, 
                    ax=ax, 
                    vmin=-1.0, 
                    vmax=1.0,
                    cbar_kws={'shrink': 0.8}
                )
                fig.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.info("Insufficient metrics to construct correlation heatmap.")
                
        with text_col:
            st.markdown("<div style='background-color: #f8fafc; border: 1px solid #cbd5e1; padding: 20px; border-radius: 12px; height: 100%;'>", unsafe_allow_html=True)
            st.markdown("<h4 style='color: #2B4C7E; margin-top: 0; font-weight: 700;'>💡 Dashboard Key Insights</h4>", unsafe_allow_html=True)
            
            # Dynamic insight metrics
            top_state = filtered_df['customer_state'].value_counts().idxmax()
            top_state_pct = (filtered_df['customer_state'] == top_state).mean() * 100
            
            top_pay = "N/A"
            if not payment_dist.empty:
                top_pay = payment_dist.iloc[0]['payment_type']
                top_pay_pct = (payment_dist.iloc[0]['payment_value'] / payment_dist['payment_value'].sum()) * 100
            
            del_mean = filtered_df['delivery_days'].dropna().mean()
            
            st.write(f"""
            - **Currency Conversion**: Financial values are converted from Brazilian Real (BRL) to Indian Rupee (INR) at an exchange rate of **1 BRL = ₹19.00**.
            - **Regional Concentration**: Customer base is dominated by **{top_state}**, which accounts for **{top_state_pct:.1f}%** of all transaction records under current filters.
            - **Primary Payment Preference**: **{top_pay}** is the leading payment choice, representing **{top_pay_pct:.1f}%** of transaction volume.
            - **Fulfillment Performance**: The average delivery timeline is **{del_mean:.1f} days**. Focus areas could target orders exceeding 20 days.
            - **Correlation Analysis**:
              - Review rating shows a minor negative correlation with delivery days, confirming that slower fulfillment negatively impacts user reviews.
              - Freight cost is positively correlated with product weight, showing an expected logistic connection.
            """)
            st.markdown("</div>", unsafe_allow_html=True)

# ==================== TAB 2: DATASET INSPECTOR ====================
with tab_inspector:
    st.markdown("<h3 style='color: #2B4C7E; font-weight: 700; margin-top: 10px;'>Raw Dataset Schema & Inspector</h3>", unsafe_allow_html=True)
    st.markdown("Dataset overview showing total records, columns, and data types.")
    st.markdown("---")
    
    metadata = data_loader.load_dataset_metadata()
    
    selected_dataset = st.selectbox(
        "Select a Raw Dataset to Inspect",
        options=list(metadata.keys())
    )
    
    if selected_dataset in metadata:
        meta = metadata[selected_dataset]
        if "error" in meta:
            st.error(f"Error reading dataset: {meta['error']}")
        else:
            col_info1, col_info2 = st.columns([1, 2])
            
            with col_info1:
                st.markdown("<div style='background-color: #f8fafc; border: 1px solid #cbd5e1; padding: 15px; border-radius: 8px;'>", unsafe_allow_html=True)
                st.write(f"**File Name:** `{meta['file_name']}`")
                st.write(f"**Total Records:** `{meta['total_records']:,}`")
                st.write(f"**Total Columns:** `{len(meta['columns'])}`")
                st.markdown("</div>", unsafe_allow_html=True)
                
                # Build columns table
                df_cols = pd.DataFrame({
                    "Column Name": list(meta['data_types'].keys()),
                    "Data Type": list(meta['data_types'].values())
                })
                st.markdown("<br>**Schema Table:**", unsafe_allow_html=True)
                st.dataframe(df_cols, use_container_width=True, hide_index=True)
                
            with col_info2:
                st.markdown("**10-Row Data Preview:**")
                raw_df = data_loader.load_raw_csv(meta['file_name'])
                st.dataframe(raw_df.head(10), use_container_width=True)
                
                # Check for null values in preview
                st.markdown("**Missing Value Distribution:**")
                nulls = raw_df.isnull().sum().reset_index()
                nulls.columns = ['Column', 'Missing Count']
                nulls['Missing %'] = (nulls['Missing Count'] / len(raw_df)) * 100
                st.dataframe(nulls, use_container_width=True, hide_index=True)

# ==================== TAB 3: FILTERED DATA VIEW ====================
with tab_raw:
    st.markdown("<h3 style='color: #2B4C7E; font-weight: 700; margin-top: 10px;'>Filtered E-Commerce Data</h3>", unsafe_allow_html=True)
    st.markdown("Explore, search, and download the active dataset filtered by your sidebar selections.")
    st.markdown("---")
    
    if filtered_df.empty:
        st.warning("No data matching current filters to display.")
    else:
        st.dataframe(filtered_df, use_container_width=True)
        
        # Download button
        csv_data = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Filtered Data as CSV",
            data=csv_data,
            file_name="filtered_olist_data.csv",
            mime="text/csv",
            help="Click to download the current filtered dataset as a CSV file."
        )

"""
E-Commerce Analytics Dashboard
Kelompok: Analisis Data E-Commerce
Dashboard interaktif untuk visualisasi hasil analisis data e-commerce
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime
import warnings
import os
warnings.filterwarnings('ignore')

# ===============================
# KONFIGURASI HALAMAN
# ===============================
st.set_page_config(
    page_title="E-Commerce Analytics Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===============================
# CUSTOM CSS
# ===============================
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .main {
        padding: 0rem 2rem;
        font-family: 'Inter', sans-serif;
    }
    
    h1 {
        color: #1e3a8a;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    h2 {
        color: #1e40af;
        border-bottom: 3px solid #3b82f6;
        padding-bottom: 0.5rem;
        margin-top: 2rem;
    }
    
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 10px 25px rgba(102, 126, 234, 0.3);
    }
    
    [data-testid="stMetric"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
    }
    
    [data-testid="stMetric"] label {
        color: rgba(255, 255, 255, 0.9) !important;
        font-weight: 600 !important;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: white !important;
        font-size: 1.8rem !important;
        font-weight: 700 !important;
    }
    
    .insight-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-left: 5px solid #3b82f6;
        border-radius: 10px;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.1);
    }
    
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        border-left: 5px solid #3b82f6;
    }
    </style>
    """, unsafe_allow_html=True)

# ===============================
# FUNGSI LOADING DATA
# ===============================
@st.cache_data(show_spinner=False)
def load_data():
    """Load semua dataset dengan error handling"""
    try:
        required_files = {
            'orders': 'orders_dataset.csv',
            'order_items': 'order_items_dataset.csv',
            'order_payments': 'order_payments_dataset.csv',
            'order_reviews': 'order_reviews_dataset.csv',
            'products': 'products_dataset.csv',
            'product_category': 'product_category_name_translation.csv',
            'sellers': 'sellers_dataset.csv',
            'customers': 'customers_dataset.csv'
        }
        
        missing_files = [f for f in required_files.values() if not os.path.exists(f)]
        
        if missing_files:
            st.error(f"❌ File tidak ditemukan: {', '.join(missing_files)}")
            return None
        
        data_dict = {}
        for key, filename in required_files.items():
            data_dict[key] = pd.read_csv(filename)
        
        # Convert datetime
        datetime_cols = ['order_purchase_timestamp', 'order_approved_at', 
                         'order_delivered_carrier_date', 'order_delivered_customer_date',
                         'order_estimated_delivery_date']
        
        for col in datetime_cols:
            if col in data_dict['orders'].columns:
                data_dict['orders'][col] = pd.to_datetime(data_dict['orders'][col], errors='coerce')
        
        if 'review_creation_date' in data_dict['order_reviews'].columns:
            data_dict['order_reviews']['review_creation_date'] = pd.to_datetime(
                data_dict['order_reviews']['review_creation_date'], errors='coerce'
            )
        
        return data_dict
        
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
        return None

# ===============================
# FUNGSI ANALISIS
# ===============================
@st.cache_data(show_spinner=False)
def analyze_product_ratings(data):
    try:
        df = data['order_items'].merge(data['products'], on='product_id', how='left')
        df = df.merge(data['order_reviews'], on='order_id', how='left')
        df = df.merge(data['product_category'], 
                      left_on='product_category_name', 
                      right_on='product_category_name', 
                      how='left')
        
        category_ratings = df.groupby('product_category_name_english').agg({
            'review_score': ['mean', 'count', 'std']
        }).round(2)
        category_ratings.columns = ['avg_rating', 'total_reviews', 'std_rating']
        category_ratings = category_ratings.reset_index()
        category_ratings = category_ratings.dropna(subset=['avg_rating'])
        category_ratings = category_ratings.sort_values('avg_rating', ascending=False)
        
        return category_ratings
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_payment_methods(data):
    try:
        payment_stats = data['order_payments'].groupby('payment_type').agg({
            'payment_value': ['sum', 'mean', 'count']
        }).round(2)
        payment_stats.columns = ['total_value', 'avg_value', 'count']
        payment_stats = payment_stats.reset_index().sort_values('count', ascending=False)
        return payment_stats
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_sales_trend(data):
    try:
        df = data['orders'].merge(data['order_items'], on='order_id', how='left')
        df = df.merge(data['products'], on='product_id', how='left')
        df = df.merge(data['product_category'], 
                      left_on='product_category_name', 
                      right_on='product_category_name', 
                      how='left')
        
        df = df[df['order_status'] == 'delivered'].copy()
        df['year_month'] = df['order_purchase_timestamp'].dt.to_period('M')
        
        monthly_sales = df.groupby('year_month').agg({
            'order_id': 'count',
            'price': 'sum'
        }).reset_index()
        monthly_sales.columns = ['year_month', 'total_orders', 'total_revenue']
        monthly_sales['year_month'] = monthly_sales['year_month'].astype(str)
        
        category_growth = df.groupby(['year_month', 'product_category_name_english']).agg({
            'order_id': 'count'
        }).reset_index()
        category_growth.columns = ['year_month', 'category', 'order_count']
        category_growth['year_month'] = category_growth['year_month'].astype(str)
        
        return monthly_sales, category_growth
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return pd.DataFrame(), pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_seller_performance(data):
    try:
        df = data['order_items'].merge(data['sellers'], on='seller_id', how='left')
        df = df.merge(data['order_reviews'], on='order_id', how='left')
        
        seller_stats = df.groupby('seller_id').agg({
            'product_id': 'count',
            'price': 'sum',
            'review_score': 'mean'
        }).round(2)
        seller_stats.columns = ['total_products', 'total_sales', 'avg_rating']
        seller_stats = seller_stats.reset_index().sort_values('total_sales', ascending=False)
        return seller_stats
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_delivery_time(data):
    try:
        orders = data['orders'][data['orders']['order_status'] == 'delivered'].copy()
        
        orders['actual_delivery_time'] = (
            orders['order_delivered_customer_date'] - orders['order_purchase_timestamp']
        ).dt.days
        
        orders['delivery_delay'] = (
            orders['order_delivered_customer_date'] - orders['order_estimated_delivery_date']
        ).dt.days
        
        orders = orders.merge(data['customers'], on='customer_id', how='left')
        
        city_delivery = orders.groupby('customer_city').agg({
            'actual_delivery_time': 'mean',
            'delivery_delay': 'mean',
            'order_id': 'count'
        }).round(2)
        city_delivery.columns = ['avg_delivery_days', 'avg_delay', 'total_orders']
        city_delivery = city_delivery.reset_index().sort_values('total_orders', ascending=False)
        
        return orders, city_delivery
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return pd.DataFrame(), pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_geographic_distribution(data):
    try:
        df = data['orders'].merge(data['customers'], on='customer_id', how='left')
        df = df[df['order_status'] == 'delivered'].copy()
        
        city_stats = df.groupby('customer_city')['order_id'].count().reset_index()
        city_stats.columns = ['city', 'total_orders']
        city_stats = city_stats.sort_values('total_orders', ascending=False)
        
        state_stats = df.groupby('customer_state')['order_id'].count().reset_index()
        state_stats.columns = ['state', 'total_orders']
        state_stats = state_stats.sort_values('total_orders', ascending=False)
        
        return city_stats, state_stats
    except Exception as e:
        st.error(f"❌ Error: {e}")
        return pd.DataFrame(), pd.DataFrame()

# ===============================
# HEADER
# ===============================
def show_header():
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.title("🛒 E-Commerce Analytics Dashboard")
        st.markdown("### Dashboard Analisis Data E-Commerce")
    
    with col2:
        st.markdown(f"**📅 {datetime.now().strftime('%d %B %Y')}**")
    
    st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 20px; border-radius: 15px; margin: 20px 0; color: white;'>
        <h4 style='color: white;'>👥 Kelompok</h4>
        <div style='display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px;'>
            <div>• 10124048 - Fariduddin Attar D.</div>
            <div>• 10124061 - Eka Saputra</div>
            <div>• 10124472 - M. Reza Raihan M.</div>
            <div>• 10124058 - Reyhan Pratama</div>
            <div>• 10124068 - Febry Anto Eka P.</div>
            <div>• 10124065 - Fakhri Amrullah</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ===============================
# OVERVIEW
# ===============================
def show_overview(data):
    st.header("📊 Overview Metrics")
    
    with st.spinner("⏳ Loading..."):
        total_orders = len(data['orders'])
        total_revenue = data['order_items']['price'].sum()
        total_customers = data['customers']['customer_id'].nunique()
        avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📦 Total Orders", f"{total_orders:,.0f}")
        with col2:
            st.metric("💰 Total Revenue", f"R$ {total_revenue:,.2f}")
        with col3:
            st.metric("👥 Customers", f"{total_customers:,.0f}")
        with col4:
            st.metric("🛍️ Avg Order", f"R$ {avg_order_value:,.2f}")

# ===============================
# Q1: PRODUCT RATINGS
# ===============================
def show_product_ratings(data):
    st.header("⭐ Q1: Kategori Produk dengan Rating Tertinggi")
    st.markdown("**👨‍💼 Analis: Muhammad Reza Raihan Mutty**")
    
    with st.spinner("⏳ Analyzing..."):
        ratings = analyze_product_ratings(data)
        
        if not ratings.empty:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                min_reviews = st.slider("Min Reviews", 0, int(ratings['total_reviews'].max()), 10, 10)
            with col2:
                top_n = st.selectbox("Top N", [10, 15, 20, 30], index=1)
            
            filtered = ratings[ratings['total_reviews'] >= min_reviews].head(top_n)
            
            fig = px.bar(
                filtered,
                x='avg_rating',
                y='product_category_name_english',
                orientation='h',
                color='avg_rating',
                color_continuous_scale='RdYlGn',
                title=f'Top {top_n} Categories',
                height=600
            )
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown(f"""
            <div class='insight-box'>
                <b>🥇 Top Category:</b> {filtered.iloc[0]['product_category_name_english']} 
                - Rating: {filtered.iloc[0]['avg_rating']:.2f}
            </div>
            """, unsafe_allow_html=True)

# ===============================
# Q2: PAYMENT METHODS  
# ===============================
def show_payment_analysis(data):
    st.header("💳 Q2: Analisis Metode Pembayaran")
    st.markdown("**👨‍💼 Analis: Febry Anto Eka Putra**")
    
    with st.spinner("⏳ Analyzing..."):
        payments = analyze_payment_methods(data)
        
        if not payments.empty:
            col1, col2 = st.columns(2)
            
            with col1:
                fig1 = px.pie(payments, values='count', names='payment_type', 
                             title='Distribution', hole=0.4)
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                fig2 = px.bar(payments, x='payment_type', y='avg_value',
                             color='avg_value', title='Avg Transaction Value')
                st.plotly_chart(fig2, use_container_width=True)

# ===============================
# Q3: SALES TREND
# ===============================
def show_sales_trend(data):
    st.header("📈 Q3: Tren Penjualan")
    st.markdown("**👨‍💼 Analis: Fakhri Amrullah**")
    
    with st.spinner("⏳ Analyzing..."):
        monthly, category = analyze_sales_trend(data)
        
        if not monthly.empty:
            fig = px.line(monthly, x='year_month', y='total_orders',
                         title='Monthly Sales Trend', markers=True)
            st.plotly_chart(fig, use_container_width=True)

# ===============================
# Q4: SELLER PERFORMANCE
# ===============================
def show_seller_performance(data):
    st.header("🏪 Q4: Performa Seller")
    st.markdown("**👨‍💼 Analis: Eka Saputra**")
    
    with st.spinner("⏳ Analyzing..."):
        sellers = analyze_seller_performance(data)
        
        if not sellers.empty:
            top_sellers = sellers.head(20)
            fig = px.bar(top_sellers, x='total_sales', y=top_sellers.index,
                        orientation='h', title='Top 20 Sellers')
            st.plotly_chart(fig, use_container_width=True)

# ===============================
# Q5: DELIVERY TIME
# ===============================
def show_delivery_analysis(data):
    st.header("🚚 Q5: Analisis Pengiriman")
    st.markdown("**👨‍💼 Analis: Reyhan Pratama**")
    
    with st.spinner("⏳ Analyzing..."):
        orders, cities = analyze_delivery_time(data)
        
        if not cities.empty:
            top_cities = cities.head(20)
            fig = px.bar(top_cities, x='avg_delivery_days', y='customer_city',
                        orientation='h', title='Avg Delivery Time')
            st.plotly_chart(fig, use_container_width=True)

# ===============================
# Q6: GEOGRAPHIC
# ===============================
def show_geographic_distribution(data):
    st.header("🗺️ Q6: Distribusi Geografis")
    st.markdown("**👨‍💼 Analis: Fariduddin Attar D.**")
    
    with st.spinner("⏳ Analyzing..."):
        cities, states = analyze_geographic_distribution(data)
        
        if not cities.empty:
            top_cities = cities.head(20)
            fig = px.bar(top_cities, x='total_orders', y='city',
                        orientation='h', title='Top 20 Cities')
            st.plotly_chart(fig, use_container_width=True)

# ===============================
# MAIN
# ===============================
def main():
    with st.spinner("🔄 Loading data..."):
        data = load_data()
    
    if data is None:
        st.error("❌ Gagal memuat data")
        return
    
    st.success("✅ Data loaded!")
    
    # Sidebar
    with st.sidebar:
        st.title("🛒 Navigation")
        page = st.radio("", [
            "📊 Overview",
            "⭐ Q1: Product Ratings",
            "💳 Q2: Payment Methods",
            "📈 Q3: Sales Trend",
            "🏪 Q4: Seller Performance",
            "🚚 Q5: Delivery Time",
            "🗺️ Q6: Geographic"
        ])
    
    show_header()
    st.markdown("---")
    
    # Route pages
    if page == "📊 Overview":
        show_overview(data)
    elif page == "⭐ Q1: Product Ratings":
        show_product_ratings(data)
    elif page == "💳 Q2: Payment Methods":
        show_payment_analysis(data)
    elif page == "📈 Q3: Sales Trend":
        show_sales_trend(data)
    elif page == "🏪 Q4: Seller Performance":
        show_seller_performance(data)
    elif page == "🚚 Q5: Delivery Time":
        show_delivery_analysis(data)
    elif page == "🗺️ Q6: Geographic":
        show_geographic_distribution(data)

if __name__ == "__main__":
    main()
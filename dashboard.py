"""
E-Commerce Analytics Dashboard
Kelompok: Analisis Data E-Commerce
Dashboard interaktif untuk visualisasi hasil analisis data e-commerce
"""

import streamlit as st
import pandas as pd
import numpy as np

# Import plotly dengan error handling
try:
    import plotly.express as px
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots
    PLOTLY_AVAILABLE = True
except ImportError:
    st.error("❌ Plotly not installed. Please add 'plotly' to requirements.txt")
    PLOTLY_AVAILABLE = False

from datetime import datetime
import warnings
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
    .main {
        padding: 0rem 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    h1 {
        color: #1f77b4;
        font-weight: 700;
    }
    h2 {
        color: #2c3e50;
        border-bottom: 2px solid #3498db;
        padding-bottom: 10px;
    }
    h3 {
        color: #34495e;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 15px;
        border-left: 5px solid #3498db;
        border-radius: 5px;
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# ===============================
# FUNGSI LOADING DATA
# ===============================
@st.cache_data(show_spinner=False)
def load_data():
    """Load semua dataset yang diperlukan dengan error handling"""
    try:
        # List semua files yang dibutuhkan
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
        
        # Check file existence
        import os
        missing_files = []
        for name, filename in required_files.items():
            if not os.path.exists(filename):
                missing_files.append(filename)
        
        if missing_files:
            st.error(f"❌ File tidak ditemukan: {', '.join(missing_files)}")
            st.info("💡 Pastikan semua file CSV berada di folder yang sama dengan dashboard.py")
            return None
        
        # Load datasets dengan progress
        data_dict = {}
        
        # Load each dataset
        data_dict['orders'] = pd.read_csv(required_files['orders'])
        data_dict['order_items'] = pd.read_csv(required_files['order_items'])
        data_dict['order_payments'] = pd.read_csv(required_files['order_payments'])
        data_dict['order_reviews'] = pd.read_csv(required_files['order_reviews'])
        data_dict['products'] = pd.read_csv(required_files['products'])
        data_dict['product_category'] = pd.read_csv(required_files['product_category'])
        data_dict['sellers'] = pd.read_csv(required_files['sellers'])
        data_dict['customers'] = pd.read_csv(required_files['customers'])
        
        # Convert datetime columns dengan error handling
        datetime_cols = ['order_purchase_timestamp', 'order_approved_at', 
                         'order_delivered_carrier_date', 'order_delivered_customer_date',
                         'order_estimated_delivery_date']
        
        for col in datetime_cols:
            if col in data_dict['orders'].columns:
                try:
                    data_dict['orders'][col] = pd.to_datetime(data_dict['orders'][col], errors='coerce')
                except Exception as e:
                    st.warning(f"⚠️ Warning: Tidak bisa convert kolom {col} ke datetime: {e}")
        
        if 'review_creation_date' in data_dict['order_reviews'].columns:
            try:
                data_dict['order_reviews']['review_creation_date'] = pd.to_datetime(
                    data_dict['order_reviews']['review_creation_date'], errors='coerce'
                )
            except Exception as e:
                st.warning(f"⚠️ Warning: Tidak bisa convert review_creation_date: {e}")
        
        return data_dict
        
    except FileNotFoundError as e:
        st.error(f"❌ File tidak ditemukan: {e}")
        st.info("💡 Pastikan semua file CSV berada di folder yang sama dengan dashboard.py")
        return None
    except pd.errors.EmptyDataError:
        st.error("❌ Salah satu file CSV kosong atau corrupt")
        return None
    except pd.errors.ParserError as e:
        st.error(f"❌ Error parsing CSV file: {e}")
        st.info("💡 Pastikan format CSV file benar")
        return None
    except Exception as e:
        st.error(f"❌ Error loading data: {str(e)}")
        st.error(f"Error type: {type(e).__name__}")
        return None

# ===============================
# FUNGSI ANALISIS
# ===============================
@st.cache_data(show_spinner=False)
def analyze_product_ratings(data):
    """Analisis rating produk per kategori"""
    try:
    try:
    # Merge datasets
    df = data['order_items'].merge(data['products'], on='product_id', how='left')
    df = df.merge(data['order_reviews'], on='order_id', how='left')
    df = df.merge(data['product_category'], 
                  left_on='product_category_name', 
                  right_on='product_category_name', 
                  how='left')
    
    # Analisis per kategori
    category_ratings = df.groupby('product_category_name_english').agg({
        'review_score': ['mean', 'count', 'std']
    }).round(2)
    category_ratings.columns = ['avg_rating', 'total_reviews', 'std_rating']
    category_ratings = category_ratings.reset_index()
    category_ratings = category_ratings.dropna(subset=['avg_rating'])
    category_ratings = category_ratings.sort_values('avg_rating', ascending=False)
    
    return category_ratings
    except Exception as e:
        st.error(f"❌ Error analyzing product ratings: {e}")
        return pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_payment_methods(data):
    """Analisis metode pembayaran"""
    try:
        payments = data['order_payments'].copy()
        
        # Analisis per metode pembayaran
        payment_stats = payments.groupby('payment_type').agg({
            'payment_value': ['sum', 'mean', 'count']
        }).round(2)
        payment_stats.columns = ['total_value', 'avg_value', 'count']
        payment_stats = payment_stats.reset_index()
        payment_stats = payment_stats.sort_values('count', ascending=False)
        
        return payment_stats
    except Exception as e:
        st.error(f"❌ Error analyzing payment methods: {e}")
        return pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_sales_trend(data):
    """Analisis tren penjualan"""
    try:
    try:
    # Merge data
    df = data['orders'].merge(data['order_items'], on='order_id', how='left')
    df = df.merge(data['products'], on='product_id', how='left')
    df = df.merge(data['product_category'], 
                  left_on='product_category_name', 
                  right_on='product_category_name', 
                  how='left')
    
    # Filter delivered orders
    df = df[df['order_status'] == 'delivered'].copy()
    
    # Extract date features
    df['year_month'] = df['order_purchase_timestamp'].dt.to_period('M')
    df['year'] = df['order_purchase_timestamp'].dt.year
    df['month'] = df['order_purchase_timestamp'].dt.month
    
    # Monthly sales trend
    monthly_sales = df.groupby('year_month').agg({
        'order_id': 'count',
        'price': 'sum'
    }).reset_index()
    monthly_sales.columns = ['year_month', 'total_orders', 'total_revenue']
    monthly_sales['year_month'] = monthly_sales['year_month'].astype(str)
    
    # Category growth
    category_growth = df.groupby(['year_month', 'product_category_name_english']).agg({
        'order_id': 'count'
    }).reset_index()
    category_growth.columns = ['year_month', 'category', 'order_count']
    category_growth['year_month'] = category_growth['year_month'].astype(str)
    
    return monthly_sales, category_growth
    except Exception as e:
        st.error(f"❌ Error analyzing sales trend: {e}")
        return pd.DataFrame(), pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_seller_performance(data):
    """Analisis performa seller"""
    try:
    try:
    # Merge data
    df = data['order_items'].merge(data['sellers'], on='seller_id', how='left')
    df = df.merge(data['order_reviews'], on='order_id', how='left')
    
    # Aggregate seller stats
    seller_stats = df.groupby('seller_id').agg({
        'product_id': 'count',
        'price': 'sum',
        'review_score': 'mean'
    }).round(2)
    seller_stats.columns = ['total_products', 'total_sales', 'avg_rating']
    seller_stats = seller_stats.reset_index()
    seller_stats = seller_stats.sort_values('total_sales', ascending=False)
    
    return seller_stats
    except Exception as e:
        st.error(f"❌ Error analyzing seller performance: {e}")
        return pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_delivery_time(data):
    """Analisis waktu pengiriman"""
    try:
        orders = data['orders'].copy()
        orders = orders[orders['order_status'] == 'delivered'].copy()
        
        # Calculate delivery time
        orders['actual_delivery_time'] = (
            orders['order_delivered_customer_date'] - orders['order_purchase_timestamp']
        ).dt.days
        
        orders['estimated_delivery_time'] = (
            orders['order_estimated_delivery_date'] - orders['order_purchase_timestamp']
        ).dt.days
        
        orders['delivery_delay'] = (
            orders['order_delivered_customer_date'] - orders['order_estimated_delivery_date']
        ).dt.days
        
        # Merge with customer city
        orders = orders.merge(data['customers'], on='customer_id', how='left')
        
        # City statistics
        city_delivery = orders.groupby('customer_city').agg({
            'actual_delivery_time': 'mean',
            'delivery_delay': 'mean',
            'order_id': 'count'
        }).round(2)
        city_delivery.columns = ['avg_delivery_days', 'avg_delay', 'total_orders']
        city_delivery = city_delivery.reset_index()
        city_delivery = city_delivery.sort_values('total_orders', ascending=False)
        
        return orders, city_delivery
    except Exception as e:
        st.error(f"❌ Error analyzing delivery time: {e}")
        return pd.DataFrame(), pd.DataFrame()

@st.cache_data(show_spinner=False)
def analyze_geographic_distribution(data):
    """Analisis distribusi geografis"""
    try:
    try:
    # Merge orders with customers
    df = data['orders'].merge(data['customers'], on='customer_id', how='left')
    df = df[df['order_status'] == 'delivered'].copy()
    
    # City statistics
    city_stats = df.groupby('customer_city').agg({
        'order_id': 'count'
    }).reset_index()
    city_stats.columns = ['city', 'total_orders']
    city_stats = city_stats.sort_values('total_orders', ascending=False)
    
    # State statistics
    state_stats = df.groupby('customer_state').agg({
        'order_id': 'count'
    }).reset_index()
    state_stats.columns = ['state', 'total_orders']
    state_stats = state_stats.sort_values('total_orders', ascending=False)
    
    return city_stats, state_stats
    except Exception as e:
        st.error(f"❌ Error analyzing geographic distribution: {e}")
        return pd.DataFrame(), pd.DataFrame()

# ===============================
# HEADER DASHBOARD
# ===============================
def show_header():
    """Tampilkan header dashboard"""
    st.title("🛒 E-Commerce Analytics Dashboard")
    st.markdown("### Dashboard Analisis Data E-Commerce Public Dataset")
    
    st.markdown("""
    <div style='background-color: #f0f2f6; padding: 20px; border-radius: 10px; margin-bottom: 20px;'>
        <h4 style='color: #2c3e50; margin: 0;'>👥 Kelompok</h4>
        <p style='margin: 5px 0;'>
            • 10124048 - Fariduddin Attar Darmaputra<br>
            • 10124061 - Eka Saputra<br>
            • 10124472 - Muhammad Reza Raihan Mutty<br>
            • 10124058 - Reyhan Pratama<br>
            • 10124068 - Febry Anto Eka Putra<br>
            • 10124065 - Fakhri Amrullah
        </p>
    </div>
    """, unsafe_allow_html=True)

# ===============================
# OVERVIEW DASHBOARD
# ===============================
def show_overview(data):
    """Tampilkan overview metrics"""
    st.header("📊 Overview Metrics")
    
    with st.spinner("Menghitung metrics..."):
        try:
            # Calculate metrics
            total_orders = len(data['orders'])
            total_revenue = data['order_items']['price'].sum()
            total_customers = data['customers']['customer_id'].nunique()
            avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
            
            # Display metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Orders", f"{total_orders:,.0f}")
            with col2:
                st.metric("Total Revenue", f"R$ {total_revenue:,.2f}")
            with col3:
                st.metric("Total Customers", f"{total_customers:,.0f}")
            with col4:
                st.metric("Avg Order Value", f"R$ {avg_order_value:,.2f}")
        except Exception as e:
            st.error(f"❌ Error calculating overview metrics: {e}")

# ===============================
# PERTANYAAN 1: RATING PRODUK
# ===============================
def show_product_ratings(data):
    """Visualisasi rating produk per kategori"""
    st.header("⭐ Pertanyaan 1: Kategori Produk dengan Rating Tertinggi")
    st.markdown("**Analis: Muhammad Reza Raihan Mutty (10124472)**")
    
    with st.spinner("Menganalisis rating produk..."):
        category_ratings = analyze_product_ratings(data)
        
        if category_ratings is not None and len(category_ratings) > 0:
            # Filter options
            col1, col2 = st.columns(2)
            with col1:
                min_reviews = st.slider(
                    "Minimum jumlah review",
                    min_value=0,
                    max_value=int(category_ratings['total_reviews'].max()),
                    value=10,
                    step=10
                )
            with col2:
                top_n = st.selectbox("Tampilkan top N kategori", [10, 15, 20, 30], index=1)
            
            filtered_data = category_ratings[category_ratings['total_reviews'] >= min_reviews]
            top_categories = filtered_data.head(top_n)
            
            # Visualization
            fig = px.bar(
                top_categories,
                x='avg_rating',
                y='product_category_name_english',
                orientation='h',
                color='avg_rating',
                color_continuous_scale='RdYlGn',
                text='avg_rating',
                title=f'Top {top_n} Kategori dengan Rating Tertinggi (Min {min_reviews} reviews)',
                labels={
                    'avg_rating': 'Average Rating',
                    'product_category_name_english': 'Product Category'
                }
            )
            fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
            fig.update_layout(height=600, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
            
            # Insights
            st.markdown("#### 💡 Key Insights")
            st.markdown(f"""
            <div class='insight-box'>
                <ul>
                    <li><b>Kategori dengan Rating Tertinggi:</b> {top_categories.iloc[0]['product_category_name_english']} 
                    dengan rating {top_categories.iloc[0]['avg_rating']:.2f} ({int(top_categories.iloc[0]['total_reviews'])} reviews)</li>
                    <li><b>Total Kategori Dianalisis:</b> {len(filtered_data)} kategori dengan minimal {min_reviews} reviews</li>
                    <li><b>Rating Rata-rata Keseluruhan:</b> {filtered_data['avg_rating'].mean():.2f}/5.0</li>
                    <li><b>Kategori dengan Review Terbanyak:</b> {filtered_data.loc[filtered_data['total_reviews'].idxmax(), 'product_category_name_english']} 
                    ({int(filtered_data['total_reviews'].max())} reviews)</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            # Data table
            with st.expander("📋 Lihat Data Detail"):
                st.dataframe(
                    top_categories.style.background_gradient(
                        subset=['avg_rating'], 
                        cmap='RdYlGn'
                    ),
                    use_container_width=True
                )
        else:
            st.warning("Data rating tidak tersedia")

# ===============================
# PERTANYAAN 2: METODE PEMBAYARAN
# ===============================
def show_payment_analysis(data):
    """Visualisasi analisis metode pembayaran"""
    st.header("💳 Pertanyaan 2: Analisis Metode Pembayaran")
    st.markdown("**Analis: Febry Anto Eka Putra (10124068)**")
    
    with st.spinner("Menganalisis metode pembayaran..."):
        payment_stats = analyze_payment_methods(data)
        
        if payment_stats is not None and len(payment_stats) > 0:
            col1, col2 = st.columns(2)
            
            # Chart 1: Payment method distribution
            with col1:
                fig1 = px.pie(
                    payment_stats,
                    values='count',
                    names='payment_type',
                    title='Distribusi Metode Pembayaran',
                    color_discrete_sequence=px.colors.qualitative.Set3
                )
                fig1.update_traces(textposition='inside', textinfo='percent+label')
                st.plotly_chart(fig1, use_container_width=True)
            
            # Chart 2: Average transaction value
            with col2:
                fig2 = px.bar(
                    payment_stats,
                    x='payment_type',
                    y='avg_value',
                    color='avg_value',
                    color_continuous_scale='Blues',
                    text='avg_value',
                    title='Rata-rata Nilai Transaksi per Metode',
                    labels={'avg_value': 'Avg Value (R$)', 'payment_type': 'Payment Type'}
                )
                fig2.update_traces(texttemplate='R$ %{text:.2f}', textposition='outside')
                st.plotly_chart(fig2, use_container_width=True)
            
            # Total value chart
            fig3 = px.bar(
                payment_stats,
                x='payment_type',
                y='total_value',
                color='total_value',
                color_continuous_scale='Greens',
                text='total_value',
                title='Total Nilai Transaksi per Metode Pembayaran',
                labels={'total_value': 'Total Value (R$)', 'payment_type': 'Payment Type'}
            )
            fig3.update_traces(texttemplate='R$ %{text:,.0f}', textposition='outside')
            st.plotly_chart(fig3, use_container_width=True)
            
            # Insights
            st.markdown("#### 💡 Key Insights")
            most_used = payment_stats.iloc[0]
            highest_avg = payment_stats.loc[payment_stats['avg_value'].idxmax()]
            
            st.markdown(f"""
            <div class='insight-box'>
                <ul>
                    <li><b>Metode Paling Populer:</b> {most_used['payment_type']} dengan {int(most_used['count'])} transaksi 
                    ({most_used['count']/payment_stats['count'].sum()*100:.1f}%)</li>
                    <li><b>Rata-rata Nilai Transaksi Tertinggi:</b> {highest_avg['payment_type']} dengan R$ {highest_avg['avg_value']:,.2f}</li>
                    <li><b>Total Revenue:</b> R$ {payment_stats['total_value'].sum():,.2f}</li>
                    <li><b>Total Transaksi:</b> {int(payment_stats['count'].sum())} transaksi</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            # Data table
            with st.expander("📋 Lihat Data Detail"):
                st.dataframe(
                    payment_stats.style.format({
                        'total_value': 'R$ {:,.2f}',
                        'avg_value': 'R$ {:,.2f}',
                        'count': '{:,.0f}'
                    }),
                    use_container_width=True
                )

# ===============================
# PERTANYAAN 3: TREN PENJUALAN
# ===============================
def show_sales_trend(data):
    """Visualisasi tren penjualan"""
    st.header("📈 Pertanyaan 3: Tren Penjualan Berdasarkan Waktu")
    st.markdown("**Analis: Fakhri Amrullah (10124065)**")
    
    with st.spinner("Menganalisis tren penjualan..."):
        monthly_sales, category_growth = analyze_sales_trend(data)
        
        if monthly_sales is not None and len(monthly_sales) > 0:
            # Monthly sales trend
            fig1 = make_subplots(
                rows=1, cols=2,
                subplot_titles=('Total Orders per Month', 'Total Revenue per Month')
            )
            
            fig1.add_trace(
                go.Scatter(
                    x=monthly_sales['year_month'],
                    y=monthly_sales['total_orders'],
                    mode='lines+markers',
                    name='Orders',
                    line=dict(color='#3498db', width=3),
                    marker=dict(size=8)
                ),
                row=1, col=1
            )
            
            fig1.add_trace(
                go.Scatter(
                    x=monthly_sales['year_month'],
                    y=monthly_sales['total_revenue'],
                    mode='lines+markers',
                    name='Revenue',
                    line=dict(color='#2ecc71', width=3),
                    marker=dict(size=8)
                ),
                row=1, col=2
            )
            
            fig1.update_xaxes(title_text="Month", row=1, col=1, tickangle=-45)
            fig1.update_xaxes(title_text="Month", row=1, col=2, tickangle=-45)
            fig1.update_yaxes(title_text="Total Orders", row=1, col=1)
            fig1.update_yaxes(title_text="Revenue (R$)", row=1, col=2)
            fig1.update_layout(height=500, showlegend=False)
            
            st.plotly_chart(fig1, use_container_width=True)
            
            # Category growth
            st.subheader("Pertumbuhan per Kategori")
            
            # Get top categories
            top_categories_list = category_growth.groupby('category')['order_count'].sum().nlargest(10).index.tolist()
            
            selected_categories = st.multiselect(
                "Pilih kategori untuk dibandingkan",
                options=top_categories_list,
                default=top_categories_list[:5]
            )
            
            if selected_categories:
                filtered_growth = category_growth[category_growth['category'].isin(selected_categories)]
                
                fig2 = px.line(
                    filtered_growth,
                    x='year_month',
                    y='order_count',
                    color='category',
                    title='Tren Penjualan per Kategori',
                    labels={'order_count': 'Number of Orders', 'year_month': 'Month'},
                    markers=True
                )
                fig2.update_xaxes(tickangle=-45)
                fig2.update_layout(height=500)
                st.plotly_chart(fig2, use_container_width=True)
            
            # Insights
            st.markdown("#### 💡 Key Insights")
            peak_month = monthly_sales.loc[monthly_sales['total_orders'].idxmax()]
            total_growth = ((monthly_sales.iloc[-1]['total_orders'] - monthly_sales.iloc[0]['total_orders']) / 
                          monthly_sales.iloc[0]['total_orders'] * 100)
            
            st.markdown(f"""
            <div class='insight-box'>
                <ul>
                    <li><b>Bulan Puncak Penjualan:</b> {peak_month['year_month']} dengan {int(peak_month['total_orders'])} orders</li>
                    <li><b>Total Growth:</b> {total_growth:.1f}% dari periode awal ke akhir</li>
                    <li><b>Rata-rata Orders per Bulan:</b> {monthly_sales['total_orders'].mean():.0f} orders</li>
                    <li><b>Rata-rata Revenue per Bulan:</b> R$ {monthly_sales['total_revenue'].mean():,.2f}</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

# ===============================
# PERTANYAAN 4: PERFORMA SELLER
# ===============================
def show_seller_performance(data):
    """Visualisasi performa seller"""
    st.header("🏪 Pertanyaan 4: Performa Seller")
    st.markdown("**Analis: Eka Saputra (10124061)**")
    
    with st.spinner("Menganalisis performa seller..."):
        seller_stats = analyze_seller_performance(data)
        
        if seller_stats is not None and len(seller_stats) > 0:
            # Filter options
            col1, col2 = st.columns(2)
            with col1:
                min_sales = st.slider(
                    "Minimum total penjualan (R$)",
                    min_value=0,
                    max_value=int(seller_stats['total_sales'].max()),
                    value=1000,
                    step=500
                )
            with col2:
                top_n = st.selectbox("Tampilkan top N seller", [10, 20, 30, 50], index=1, key='seller_top_n')
            
            filtered_sellers = seller_stats[seller_stats['total_sales'] >= min_sales].head(top_n)
            
            # Visualization
            col1, col2 = st.columns(2)
            
            with col1:
                fig1 = px.bar(
                    filtered_sellers.head(20),
                    x='total_sales',
                    y=filtered_sellers.head(20).index,
                    orientation='h',
                    color='total_sales',
                    color_continuous_scale='Blues',
                    text='total_sales',
                    title=f'Top 20 Seller by Total Sales',
                    labels={'total_sales': 'Total Sales (R$)', 'index': 'Seller Rank'}
                )
                fig1.update_traces(texttemplate='R$ %{text:,.0f}', textposition='outside')
                fig1.update_layout(height=600, showlegend=False)
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                fig2 = px.scatter(
                    filtered_sellers,
                    x='total_products',
                    y='avg_rating',
                    size='total_sales',
                    color='avg_rating',
                    color_continuous_scale='RdYlGn',
                    title='Seller Performance: Products vs Rating',
                    labels={
                        'total_products': 'Total Products',
                        'avg_rating': 'Average Rating',
                        'total_sales': 'Total Sales (R$)'
                    },
                    hover_data=['total_sales']
                )
                fig2.update_layout(height=600)
                st.plotly_chart(fig2, use_container_width=True)
            
            # Distribution charts
            col1, col2 = st.columns(2)
            
            with col1:
                fig3 = px.histogram(
                    filtered_sellers,
                    x='total_products',
                    nbins=20,
                    title='Distribusi Jumlah Produk per Seller',
                    labels={'total_products': 'Number of Products'},
                    color_discrete_sequence=['#e74c3c']
                )
                st.plotly_chart(fig3, use_container_width=True)
            
            with col2:
                fig4 = px.histogram(
                    filtered_sellers,
                    x='avg_rating',
                    nbins=20,
                    title='Distribusi Rating Seller',
                    labels={'avg_rating': 'Average Rating'},
                    color_discrete_sequence=['#f39c12']
                )
                st.plotly_chart(fig4, use_container_width=True)
            
            # Insights
            st.markdown("#### 💡 Key Insights")
            top_seller = filtered_sellers.iloc[0]
            highest_rated = filtered_sellers.loc[filtered_sellers['avg_rating'].idxmax()]
            
            st.markdown(f"""
            <div class='insight-box'>
                <ul>
                    <li><b>Top Seller by Sales:</b> Seller dengan total penjualan R$ {top_seller['total_sales']:,.2f} 
                    dan {int(top_seller['total_products'])} produk</li>
                    <li><b>Highest Rated Seller:</b> Rating {highest_rated['avg_rating']:.2f} dengan total penjualan 
                    R$ {highest_rated['total_sales']:,.2f}</li>
                    <li><b>Rata-rata Produk per Seller:</b> {filtered_sellers['total_products'].mean():.1f} produk</li>
                    <li><b>Rata-rata Rating Seller:</b> {filtered_sellers['avg_rating'].mean():.2f}/5.0</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            # Data table
            with st.expander("📋 Lihat Data Detail"):
                st.dataframe(
                    filtered_sellers.head(50).style.format({
                        'total_sales': 'R$ {:,.2f}',
                        'avg_rating': '{:.2f}',
                        'total_products': '{:.0f}'
                    }).background_gradient(subset=['total_sales'], cmap='Blues'),
                    use_container_width=True
                )

# ===============================
# PERTANYAAN 5: WAKTU PENGIRIMAN
# ===============================
def show_delivery_analysis(data):
    """Visualisasi analisis waktu pengiriman"""
    st.header("🚚 Pertanyaan 5: Analisis Waktu Pengiriman")
    st.markdown("**Analis: Reyhan Pratama (10124058)**")
    
    with st.spinner("Menganalisis waktu pengiriman..."):
        orders, city_delivery = analyze_delivery_time(data)
        
        if city_delivery is not None and len(city_delivery) > 0:
            # Filter
            top_n_cities = st.slider("Tampilkan top N kota", 10, 50, 20, 5)
            top_cities = city_delivery.head(top_n_cities)
            
            # Visualization
            col1, col2 = st.columns(2)
            
            with col1:
                fig1 = px.bar(
                    top_cities,
                    x='avg_delivery_days',
                    y='customer_city',
                    orientation='h',
                    color='avg_delivery_days',
                    color_continuous_scale='RdYlGn_r',
                    text='avg_delivery_days',
                    title=f'Rata-rata Waktu Pengiriman - Top {top_n_cities} Cities',
                    labels={'avg_delivery_days': 'Avg Delivery Days', 'customer_city': 'City'}
                )
                fig1.update_traces(texttemplate='%{text:.1f} days', textposition='outside')
                fig1.update_layout(height=600, showlegend=False)
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                fig2 = px.bar(
                    top_cities,
                    x='avg_delay',
                    y='customer_city',
                    orientation='h',
                    color='avg_delay',
                    color_continuous_scale='RdYlGn_r',
                    text='avg_delay',
                    title=f'Rata-rata Keterlambatan - Top {top_n_cities} Cities',
                    labels={'avg_delay': 'Avg Delay (days)', 'customer_city': 'City'}
                )
                fig2.update_traces(texttemplate='%{text:.1f} days', textposition='outside')
                fig2.update_layout(height=600, showlegend=False)
                st.plotly_chart(fig2, use_container_width=True)
            
            # Distribution
            col1, col2 = st.columns(2)
            
            with col1:
                fig3 = px.histogram(
                    orders.dropna(subset=['actual_delivery_time']),
                    x='actual_delivery_time',
                    nbins=50,
                    title='Distribusi Waktu Pengiriman Aktual',
                    labels={'actual_delivery_time': 'Delivery Time (days)'},
                    color_discrete_sequence=['#3498db']
                )
                st.plotly_chart(fig3, use_container_width=True)
            
            with col2:
                fig4 = px.histogram(
                    orders.dropna(subset=['delivery_delay']),
                    x='delivery_delay',
                    nbins=50,
                    title='Distribusi Keterlambatan Pengiriman',
                    labels={'delivery_delay': 'Delay (days)'},
                    color_discrete_sequence=['#e74c3c']
                )
                st.plotly_chart(fig4, use_container_width=True)
            
            # Insights
            st.markdown("#### 💡 Key Insights")
            avg_delivery = orders['actual_delivery_time'].mean()
            avg_delay = orders['delivery_delay'].mean()
            on_time_rate = (orders['delivery_delay'] <= 0).sum() / len(orders) * 100
            
            fastest_city = city_delivery.loc[city_delivery['avg_delivery_days'].idxmin()]
            slowest_city = city_delivery.loc[city_delivery['avg_delivery_days'].idxmax()]
            
            st.markdown(f"""
            <div class='insight-box'>
                <ul>
                    <li><b>Rata-rata Waktu Pengiriman:</b> {avg_delivery:.1f} hari</li>
                    <li><b>Rata-rata Keterlambatan:</b> {avg_delay:.1f} hari</li>
                    <li><b>Tingkat Pengiriman Tepat Waktu:</b> {on_time_rate:.1f}%</li>
                    <li><b>Kota Tercepat:</b> {fastest_city['customer_city']} ({fastest_city['avg_delivery_days']:.1f} hari)</li>
                    <li><b>Kota Terlama:</b> {slowest_city['customer_city']} ({slowest_city['avg_delivery_days']:.1f} hari)</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            # Data table
            with st.expander("📋 Lihat Data Detail"):
                st.dataframe(
                    top_cities.style.format({
                        'avg_delivery_days': '{:.2f}',
                        'avg_delay': '{:.2f}',
                        'total_orders': '{:,.0f}'
                    }).background_gradient(subset=['avg_delivery_days'], cmap='RdYlGn_r'),
                    use_container_width=True
                )

# ===============================
# PERTANYAAN 6: DISTRIBUSI GEOGRAFIS
# ===============================
def show_geographic_distribution(data):
    """Visualisasi distribusi geografis"""
    st.header("🗺️ Pertanyaan 6: Distribusi Geografis Volume Pesanan")
    st.markdown("**Analis: Fariduddin Attar Darmaputra (10124048)**")
    
    with st.spinner("Menganalisis distribusi geografis..."):
        city_stats, state_stats = analyze_geographic_distribution(data)
        
        if city_stats is not None and len(city_stats) > 0:
            # Visualization options
            col1, col2 = st.columns(2)
            with col1:
                view_type = st.radio("Pilih view", ["City", "State"], horizontal=True)
            with col2:
                if view_type == "City":
                    top_n = st.slider("Tampilkan top N", 10, 50, 20, 5, key='geo_slider')
                else:
                    top_n = min(len(state_stats), 27)  # All states
            
            if view_type == "City":
                display_data = city_stats.head(top_n)
                y_col = 'city'
                title_prefix = 'Cities'
            else:
                display_data = state_stats.head(top_n)
                y_col = 'state'
                title_prefix = 'States'
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                fig1 = px.bar(
                    display_data,
                    x='total_orders',
                    y=y_col,
                    orientation='h',
                    color='total_orders',
                    color_continuous_scale='Viridis',
                    text='total_orders',
                    title=f'Top {len(display_data)} {title_prefix} by Order Volume',
                    labels={'total_orders': 'Total Orders', y_col: title_prefix[:-1]}
                )
                fig1.update_traces(texttemplate='%{text:,.0f}', textposition='outside')
                fig1.update_layout(height=600, showlegend=False)
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                if view_type == "City":
                    pie_data = city_stats.head(10)
                else:
                    pie_data = state_stats.head(10)
                
                fig2 = px.pie(
                    pie_data,
                    values='total_orders',
                    names=y_col,
                    title=f'Distribution - Top 10 {title_prefix}',
                    color_discrete_sequence=px.colors.qualitative.Set3
                )
                fig2.update_traces(textposition='inside', textinfo='percent+label')
                fig2.update_layout(height=600)
                st.plotly_chart(fig2, use_container_width=True)
            
            # Treemap
            if view_type == "City":
                treemap_data = city_stats.head(30)
            else:
                treemap_data = state_stats
            
            fig3 = px.treemap(
                treemap_data,
                path=[y_col],
                values='total_orders',
                title=f'Treemap: Order Distribution Across {title_prefix}',
                color='total_orders',
                color_continuous_scale='Blues'
            )
            fig3.update_layout(height=500)
            st.plotly_chart(fig3, use_container_width=True)
            
            # Insights
            st.markdown("#### 💡 Key Insights")
            
            if view_type == "City":
                top_city = city_stats.iloc[0]
                top_5_pct = city_stats.head(5)['total_orders'].sum() / city_stats['total_orders'].sum() * 100
                
                st.markdown(f"""
                <div class='insight-box'>
                    <ul>
                        <li><b>Kota Teratas:</b> {top_city['city']} dengan {int(top_city['total_orders'])} orders 
                        ({top_city['total_orders']/city_stats['total_orders'].sum()*100:.1f}% dari total)</li>
                        <li><b>Konsentrasi Top 5 Cities:</b> {top_5_pct:.1f}% dari total pesanan</li>
                        <li><b>Total Kota:</b> {len(city_stats)} kota</li>
                        <li><b>Rata-rata Orders per Kota:</b> {city_stats['total_orders'].mean():.0f} orders</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            else:
                top_state = state_stats.iloc[0]
                top_3_pct = state_stats.head(3)['total_orders'].sum() / state_stats['total_orders'].sum() * 100
                
                st.markdown(f"""
                <div class='insight-box'>
                    <ul>
                        <li><b>State Teratas:</b> {top_state['state']} dengan {int(top_state['total_orders'])} orders 
                        ({top_state['total_orders']/state_stats['total_orders'].sum()*100:.1f}% dari total)</li>
                        <li><b>Konsentrasi Top 3 States:</b> {top_3_pct:.1f}% dari total pesanan</li>
                        <li><b>Total States:</b> {len(state_stats)} states</li>
                        <li><b>Rata-rata Orders per State:</b> {state_stats['total_orders'].mean():.0f} orders</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            # Data table
            with st.expander("📋 Lihat Data Detail"):
                st.dataframe(
                    display_data.style.format({
                        'total_orders': '{:,.0f}'
                    }).background_gradient(subset=['total_orders'], cmap='Viridis'),
                    use_container_width=True
                )

# ===============================
# MAIN APP
# ===============================
def main():
    """Main application"""
    # Load data with spinner
    with st.spinner("🔄 Loading data... Mohon tunggu sebentar..."):
        data = load_data()
    
    if data is None:
        st.error("❌ Gagal memuat data. Pastikan semua file CSV tersedia.")
        st.info("""
        📝 **Cara mengatasi masalah ini:**
        1. Pastikan semua 8 file CSV berada di folder yang sama dengan dashboard.py
        2. Cek nama file CSV (case-sensitive)
        3. Pastikan file CSV tidak corrupt
        4. File yang dibutuhkan:
           - orders_dataset.csv
           - order_items_dataset.csv
           - order_payments_dataset.csv
           - order_reviews_dataset.csv
           - products_dataset.csv
           - product_category_name_translation.csv
           - sellers_dataset.csv
           - customers_dataset.csv
        """)
        return
    
    # Success message
    st.success("✅ Data berhasil dimuat!")
    
    # Sidebar
    st.sidebar.title("🛒 Navigation")
    st.sidebar.markdown("---")
    
    page = st.sidebar.radio(
        "Pilih Halaman",
        [
            "📊 Overview",
            "⭐ Q1: Product Ratings",
            "💳 Q2: Payment Methods",
            "📈 Q3: Sales Trend",
            "🏪 Q4: Seller Performance",
            "🚚 Q5: Delivery Time",
            "🗺️ Q6: Geographic Distribution"
        ]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    ### 📚 About
    Dashboard ini dibuat untuk menganalisis data E-Commerce Public Dataset 
    sebagai submission UAS Pemrograman Dasar Sains Data.
    
    **Dataset:** Brazilian E-Commerce Public Dataset by Olist
    """)
    
    # Show header
    show_header()
    st.markdown("---")
    
    # Route pages with try-except for safety
    try:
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
        elif page == "🗺️ Q6: Geographic Distribution":
            show_geographic_distribution(data)
    except Exception as e:
        st.error(f"❌ Error menampilkan halaman: {e}")
        st.error(f"Error type: {type(e).__name__}")
        st.info("💡 Coba refresh halaman atau pilih halaman lain")

if __name__ == "__main__":
    main()
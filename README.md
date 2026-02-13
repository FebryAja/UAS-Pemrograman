# 🛒 E-Commerce Analytics Dashboard

Dashboard interaktif untuk analisis data E-Commerce Public Dataset sebagai submission UAS Pemrograman Dasar Sains Data.

## 👥 Kelompok

- **10124048** - Fariduddin Attar Darmaputra
- **10124061** - Eka Saputra  
- **10124472** - Muhammad Reza Raihan Mutty
- **10124058** - Reyhan Pratama
- **10124068** - Febry Anto Eka Putra
- **10124065** - Fakhri Amrullah

## 📊 Tentang Proyek

Dashboard ini menganalisis Brazilian E-Commerce Public Dataset dari Olist untuk menjawab 6 pertanyaan bisnis utama:

1. **Kategori Produk dengan Rating Tertinggi** - Analisis rating produk per kategori
2. **Analisis Metode Pembayaran** - Metode pembayaran paling populer dan nilai transaksi
3. **Tren Penjualan** - Pola penjualan berdasarkan waktu dan kategori
4. **Performa Seller** - Evaluasi kinerja seller berdasarkan penjualan dan rating
5. **Waktu Pengiriman** - Analisis efisiensi pengiriman per kota
6. **Distribusi Geografis** - Pemetaan volume pesanan per wilayah

## 🚀 Cara Menjalankan

### Prerequisites

- Python 3.8 atau lebih tinggi
- pip (Python package manager)

### Instalasi

1. Clone repository ini:
```bash
git clone <repository-url>
cd ecommerce-dashboard
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Pastikan semua file CSV dataset tersedia di folder yang sama dengan `dashboard.py`:
   - `orders_dataset.csv`
   - `order_items_dataset.csv`
   - `order_payments_dataset.csv`
   - `order_reviews_dataset.csv`
   - `products_dataset.csv`
   - `product_category_name_translation.csv`
   - `sellers_dataset.csv`
   - `customers_dataset.csv`

4. Jalankan aplikasi:
```bash
streamlit run dashboard.py
```

5. Buka browser dan akses `http://localhost:8501`

## 📁 Struktur File

```
ecommerce-dashboard/
│
├── dashboard.py                              # Main dashboard application
├── requirements.txt                          # Python dependencies
├── README.md                                 # Dokumentasi proyek
├── ecommerce_analysis.ipynb                  # Jupyter notebook analisis
│
└── datasets/                                 # Folder dataset
    ├── orders_dataset.csv
    ├── order_items_dataset.csv
    ├── order_payments_dataset.csv
    ├── order_reviews_dataset.csv
    ├── products_dataset.csv
    ├── product_category_name_translation.csv
    ├── sellers_dataset.csv
    └── customers_dataset.csv
```

## 🎯 Fitur Dashboard

### 1. Overview Metrics
- Total Orders
- Total Revenue
- Total Customers
- Average Order Value

### 2. Analisis per Pertanyaan

#### Q1: Product Ratings (Muhammad Reza Raihan Mutty)
- Bar chart kategori dengan rating tertinggi
- Filter berdasarkan minimum jumlah review
- Insight tentang kategori terbaik

#### Q2: Payment Methods (Febry Anto Eka Putra)
- Pie chart distribusi metode pembayaran
- Bar chart nilai transaksi rata-rata
- Total revenue per metode pembayaran

#### Q3: Sales Trend (Fakhri Amrullah)
- Line chart tren orders dan revenue bulanan
- Analisis pertumbuhan per kategori produk
- Perbandingan multi kategori

#### Q4: Seller Performance (Eka Saputra)
- Top sellers berdasarkan total penjualan
- Scatter plot produk vs rating
- Distribusi jumlah produk dan rating

#### Q5: Delivery Time (Reyhan Pratama)
- Bar chart waktu pengiriman per kota
- Analisis keterlambatan pengiriman
- Histogram distribusi waktu pengiriman

#### Q6: Geographic Distribution (Fariduddin Attar Darmaputra)
- Bar chart volume pesanan per kota/state
- Pie chart proporsi wilayah
- Treemap distribusi geografis

## 🔧 Teknologi yang Digunakan

- **Streamlit**: Framework untuk web dashboard
- **Pandas**: Data manipulation dan analysis
- **Plotly**: Interactive visualizations
- **NumPy**: Numerical computing

## 📈 Dataset

Dataset yang digunakan adalah **Brazilian E-Commerce Public Dataset by Olist** yang berisi informasi tentang:
- 100k+ orders dari 2016-2018
- Multiple marketplaces di Brazil
- Order details, reviews, payments, dan geolocation

## 🎨 Visualisasi

Dashboard menggunakan berbagai jenis visualisasi:
- Bar Charts (horizontal & vertical)
- Line Charts dengan markers
- Scatter Plots
- Pie Charts
- Histograms
- Treemaps
- Interactive filters dan controls

## 💡 Key Insights

Setiap halaman analisis menyediakan:
- ✅ Visualisasi interaktif
- ✅ Insight boxes dengan findings utama
- ✅ Data tables yang dapat di-expand
- ✅ Filter dan kontrol dinamis
- ✅ Penjelasan lengkap untuk setiap metrik

## 🌐 Deployment

### Streamlit Cloud

1. Push repository ke GitHub
2. Buka [share.streamlit.io](https://share.streamlit.io)
3. Connect repository GitHub Anda
4. Deploy aplikasi

### URL Demo
[Akan diisi setelah deployment]

## 📝 Lisensi

Project ini dibuat untuk keperluan akademik sebagai submission UAS.

## 📧 Kontak

Untuk pertanyaan atau saran, silakan hubungi anggota kelompok melalui email institusi.

---

**Dibuat dengan ❤️ untuk UAS Pemrograman Dasar Sains Data 2025/2026**

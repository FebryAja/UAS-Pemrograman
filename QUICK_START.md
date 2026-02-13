# 🚀 Quick Start Guide - E-Commerce Analytics Dashboard

## Langkah Cepat (5 Menit)

### 1️⃣ Setup Lokal

```bash
# Install dependencies
pip install -r requirements.txt

# Jalankan dashboard
streamlit run dashboard.py
```

Dashboard akan terbuka di browser pada `http://localhost:8501`

### 2️⃣ Deploy ke Streamlit Cloud

1. **Upload ke GitHub**:
   - Buat repository baru (Public)
   - Upload semua file termasuk CSV datasets
   - Push ke GitHub

2. **Deploy**:
   - Buka https://share.streamlit.io
   - Sign in with GitHub
   - Klik "New app"
   - Pilih repository dan branch
   - Set main file: `dashboard.py`
   - Klik "Deploy!"

3. **Selesai!**
   - Dashboard akan live dalam 2-5 menit
   - Dapatkan URL publik

### 3️⃣ Buat Video

Gunakan `VIDEO_SCRIPT.md` sebagai panduan:
- Durasi: 7-10 menit
- Record screen saat demo dashboard
- Upload ke YouTube (unlisted/public)

---

## 📦 File Structure

```
ecommerce-dashboard/
├── dashboard.py                    # Main app ⭐
├── requirements.txt                # Dependencies
├── README.md                       # Dokumentasi lengkap
├── DEPLOYMENT_GUIDE.md            # Panduan deploy detail
├── VIDEO_SCRIPT.md                # Script untuk video
├── SUBMISSION_CHECKLIST.md        # Checklist lengkap
├── .gitignore                     # Git ignore
│
└── Data Files (8 CSV):
    ├── orders_dataset.csv
    ├── order_items_dataset.csv
    ├── order_payments_dataset.csv
    ├── order_reviews_dataset.csv
    ├── products_dataset.csv
    ├── product_category_name_translation.csv
    ├── sellers_dataset.csv
    └── customers_dataset.csv
```

---

## ✅ Submission Checklist

- [ ] GitHub repository (Public)
- [ ] Dashboard deployed dan accessible
- [ ] Video presentasi uploaded
- [ ] Submit 3 URLs:
  - GitHub repo
  - Dashboard URL
  - Video URL

---

## 💡 Tips Penting

1. **Test Local First**: Pastikan dashboard jalan sempurna di komputer
2. **Check CSV Files**: Semua 8 file CSV harus ada
3. **Public Repository**: Harus public untuk Streamlit free tier
4. **Video Quality**: Audio jelas, screen recording smooth
5. **Documentation**: README.md yang informatif

---

## 🆘 Troubleshooting

**Dashboard error?**
→ Check `requirements.txt` dan CSV file paths

**Deploy gagal?**
→ Lihat logs di Streamlit Cloud

**Need help?**
→ Baca `DEPLOYMENT_GUIDE.md` untuk detail

---

## 🎯 Target Nilai: 90+

Untuk mendapat nilai maksimal:
- ✅ Semua fitur berfungsi sempurna
- ✅ Visualisasi interaktif dan informatif
- ✅ Dokumentasi lengkap dan jelas
- ✅ Video presentasi profesional
- ✅ Code terorganisir dengan baik

---

**Ready to start? Let's go! 🚀**

**Questions? Check the detailed guides:**
- `README.md` - Full documentation
- `DEPLOYMENT_GUIDE.md` - Step-by-step deployment
- `VIDEO_SCRIPT.md` - Presentation guide
- `SUBMISSION_CHECKLIST.md` - Complete checklist

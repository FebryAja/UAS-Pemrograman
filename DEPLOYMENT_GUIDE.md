# 🚀 Panduan Deployment ke Streamlit Cloud

## Langkah-langkah Deploy

### 1. Persiapan Repository GitHub

1. **Buat Repository Baru di GitHub**
   - Login ke GitHub
   - Klik tombol "New Repository"
   - Beri nama: `ecommerce-analytics-dashboard` (atau nama lain)
   - Set visibility: **Public** (penting untuk free tier Streamlit Cloud)
   - Jangan centang "Initialize with README" (karena kita sudah punya)

2. **Upload Files ke GitHub**
   
   Cara 1: Melalui Git Command Line
   ```bash
   cd ecommerce-dashboard
   git init
   git add .
   git commit -m "Initial commit - E-Commerce Analytics Dashboard"
   git branch -M main
   git remote add origin https://github.com/USERNAME/ecommerce-analytics-dashboard.git
   git push -u origin main
   ```
   
   Cara 2: Melalui GitHub Desktop
   - Buka GitHub Desktop
   - Pilih "Add Local Repository"
   - Pilih folder `ecommerce-dashboard`
   - Commit dan push ke GitHub

   Cara 3: Drag & Drop di GitHub Web
   - Buka repository di GitHub
   - Klik "uploading an existing file"
   - Drag semua file ke browser
   - Commit changes

3. **Pastikan File-file Penting Ada**
   - ✅ `dashboard.py`
   - ✅ `requirements.txt`
   - ✅ `README.md`
   - ✅ Semua file CSV dataset
   - ✅ `.gitignore`

### 2. Deploy ke Streamlit Cloud

1. **Buka Streamlit Cloud**
   - Kunjungi: https://share.streamlit.io
   - Klik "Sign up" atau "Sign in with GitHub"
   - Authorize Streamlit untuk mengakses GitHub Anda

2. **Deploy Aplikasi**
   - Klik tombol "New app"
   - Pilih:
     - **Repository**: `USERNAME/ecommerce-analytics-dashboard`
     - **Branch**: `main`
     - **Main file path**: `dashboard.py`
   - Klik "Deploy!"

3. **Tunggu Proses Deployment**
   - Streamlit akan menginstall dependencies dari `requirements.txt`
   - Proses biasanya memakan waktu 2-5 menit
   - Anda bisa melihat log real-time

4. **Dashboard Siap!**
   - Setelah selesai, Anda akan mendapat URL publik
   - Format: `https://USERNAME-ecommerce-analytics-dashboard-XXXXX.streamlit.app`
   - Dashboard bisa diakses oleh siapa saja!

### 3. Troubleshooting

#### Problem: "Module not found"
**Solusi**: Pastikan semua library ada di `requirements.txt`

#### Problem: "File not found - CSV"
**Solusi**: 
- Pastikan semua CSV file sudah di-push ke GitHub
- Cek nama file (case-sensitive)
- Verifikasi path di kode

#### Problem: "Memory limit exceeded"
**Solusi**:
- Hapus data yang tidak perlu
- Gunakan sampling untuk dataset besar
- Optimize loading dengan `@st.cache_data`

#### Problem: Aplikasi lambat
**Solusi**:
- Gunakan caching dengan `@st.cache_data`
- Reduce ukuran dataset jika terlalu besar
- Optimize query dan filtering

### 4. Update Dashboard

Jika Anda melakukan perubahan pada code:

```bash
git add .
git commit -m "Update: descripsi perubahan"
git push
```

Streamlit Cloud akan otomatis re-deploy aplikasi Anda!

### 5. Settings Dashboard (Opsional)

Di Streamlit Cloud dashboard, Anda bisa:
- **Rename app**: Ubah nama aplikasi
- **Delete app**: Hapus deployment
- **Reboot app**: Restart aplikasi
- **View logs**: Lihat error logs
- **Settings**: 
  - Add secrets (untuk API keys)
  - Set custom domain (paid feature)

### 6. Monitoring

- **Viewer Analytics**: Lihat berapa banyak yang mengakses
- **Resource Usage**: Monitor CPU dan memory usage
- **Error Logs**: Debug masalah

## 📊 Best Practices

1. **Optimize Loading**
   ```python
   @st.cache_data
   def load_data():
       # Your loading logic
       pass
   ```

2. **Add Loading Indicators**
   ```python
   with st.spinner("Loading..."):
       # Time consuming operations
       pass
   ```

3. **Handle Errors Gracefully**
   ```python
   try:
       # Your code
   except Exception as e:
       st.error(f"Error: {e}")
   ```

4. **Test Locally First**
   ```bash
   streamlit run dashboard.py
   ```

## 🎯 Checklist Sebelum Deploy

- [ ] Semua file CSV tersedia
- [ ] `requirements.txt` lengkap
- [ ] Kode sudah ditest locally
- [ ] README.md informatif
- [ ] No hardcoded passwords/API keys
- [ ] File size tidak terlalu besar (< 100MB per file)
- [ ] Repository set ke Public

## 📝 Catatan Penting

- **Free Tier Limits**:
  - 1 private app
  - Unlimited public apps
  - 1 GB storage per app
  - Community Cloud resources

- **Repository harus Public** untuk free tier
- Dashboard bisa diakses siapa saja dengan URL
- Auto-deploy saat ada git push

## 🔗 Links Berguna

- Streamlit Cloud: https://share.streamlit.io
- Streamlit Docs: https://docs.streamlit.io
- Streamlit Forum: https://discuss.streamlit.io
- Community Cloud Docs: https://docs.streamlit.io/streamlit-community-cloud

---

**Good luck dengan deployment! 🎉**

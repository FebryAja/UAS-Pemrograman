# 🎬 Script Video Presentasi Dashboard
## E-Commerce Analytics Dashboard - UAS Pemrograman Dasar Sains Data

**Durasi Target**: 5-7 menit

---

## OPENING (30 detik)

**[Scene: Title slide atau dashboard homepage]**

**Presenter:**
"Selamat pagi/siang, Bapak/Ibu dosen dan teman-teman. Kami dari kelompok [nama kelompok] akan mempresentasikan submission UAS kami yang berjudul 'E-Commerce Analytics Dashboard'.

Anggota kelompok kami terdiri dari:
- Fariduddin Attar Darmaputra (10124048)
- Eka Saputra (10124061)
- Muhammad Reza Raihan Mutty (10124472)
- Reyhan Pratama (10124058)
- Febry Anto Eka Putra (10124068)
- Fakhri Amrullah (10124065)"

---

## BAGIAN 1: PENGENALAN PROYEK (1 menit)

**[Scene: Navigate ke Overview page]**

**Presenter:**
"Dashboard yang kami buat ini menganalisis Brazilian E-Commerce Public Dataset dari Olist, yang berisi lebih dari 100,000 transaksi dari tahun 2016 hingga 2018.

Kami menggunakan dataset ini untuk menjawab 6 pertanyaan bisnis utama yang mencakup:
1. Analisis rating produk
2. Metode pembayaran
3. Tren penjualan
4. Performa seller
5. Waktu pengiriman
6. Distribusi geografis

Mari kita lihat overview metrics terlebih dahulu..."

**[Scene: Tunjukkan overview metrics]**

"Seperti yang bisa kita lihat, dataset ini mencakup [sebutkan angka] total orders, dengan revenue [sebutkan angka], melayani [sebutkan angka] customers, dengan rata-rata nilai order sebesar [sebutkan angka]."

---

## BAGIAN 2: ANALISIS PERTANYAAN BISNIS

### Q1: Product Ratings (1 menit)
**Presenter: Muhammad Reza**

**[Scene: Navigate ke Q1 page]**

"Pertanyaan pertama yang kami analisis adalah kategori produk apa yang memiliki rating tertinggi.

Dari visualisasi ini, kita dapat melihat bahwa [sebutkan kategori top 3] adalah kategori dengan rating tertinggi. Secara khusus, kategori [nama kategori] memiliki rating [angka] dengan [jumlah] reviews.

**[Demo filter]**
Dashboard ini juga memiliki fitur filtering, di mana kita bisa mengatur minimum jumlah review untuk memastikan data yang kita lihat representatif.

Key insight yang kami dapatkan adalah [sebutkan 2-3 insight penting dari insight box]."

---

### Q2: Payment Methods (1 menit)
**Presenter: Febry**

**[Scene: Navigate ke Q2 page]**

"Selanjutnya, kami menganalisis metode pembayaran yang paling sering digunakan.

**[Tunjukkan pie chart]**
Dari pie chart ini, terlihat bahwa [nama metode] adalah metode pembayaran paling populer dengan [persentase]% dari total transaksi.

**[Tunjukkan bar charts]**
Namun, jika kita lihat rata-rata nilai transaksi, [nama metode] memiliki nilai transaksi tertinggi sebesar [angka].

Insight penting yang kami temukan adalah [sebutkan key insights]."

---

### Q3: Sales Trend (1 menit)
**Presenter: Fakhri**

**[Scene: Navigate ke Q3 page]**

"Pertanyaan ketiga fokus pada tren penjualan berdasarkan waktu.

**[Tunjukkan line charts]**
Dari grafik tren bulanan, kita bisa lihat bahwa [bulan/periode] adalah puncak penjualan dengan [angka] orders dan revenue sebesar [angka].

**[Demo category comparison]**
Dashboard ini juga memungkinkan kita membandingkan pertumbuhan antar kategori. Mari saya pilih beberapa kategori...

Seperti yang terlihat, kategori [nama] menunjukkan pertumbuhan paling konsisten.

Growth rate dari awal hingga akhir periode adalah [angka]%, yang menunjukkan [interpretasi]."

---

### Q4: Seller Performance (1 menit)
**Presenter: Eka**

**[Scene: Navigate ke Q4 page]**

"Kami juga menganalisis performa para seller di platform ini.

**[Tunjukkan bar chart top sellers]**
Top seller memiliki total penjualan mencapai [angka], dengan [jumlah] produk yang dijual.

**[Tunjukkan scatter plot]**
Yang menarik dari scatter plot ini adalah hubungan antara jumlah produk dan rating. Kita bisa lihat bahwa [observasi tentang korelasi].

**[Tunjukkan histograms]**
Dari distribusi, rata-rata seller memiliki [angka] produk dengan rating rata-rata [angka]."

---

### Q5: Delivery Time (1 menit)
**Presenter: Reyhan**

**[Scene: Navigate ke Q5 page]**

"Pertanyaan kelima menganalisis efisiensi pengiriman.

**[Tunjukkan delivery charts]**
Rata-rata waktu pengiriman adalah [angka] hari, dengan tingkat ketepatan waktu sebesar [persentase]%.

Kota tercepat adalah [nama kota] dengan rata-rata [angka] hari, sementara [nama kota] memiliki waktu pengiriman terlama.

**[Tunjukkan delay analysis]**
Analisis keterlambatan menunjukkan bahwa [interpretasi tentang delay patterns]."

---

### Q6: Geographic Distribution (1 menit)
**Presenter: Fariduddin**

**[Scene: Navigate ke Q6 page]**

"Terakhir, kami menganalisis distribusi geografis pesanan.

**[Switch between City and State view]**
Dashboard ini memiliki toggle untuk melihat data per kota atau per state.

**[Tunjukkan visualizations]**
São Paulo mendominasi dengan [persentase]% dari total pesanan, diikuti oleh [kota-kota lain].

**[Tunjukkan treemap]**
Treemap ini memberikan gambaran visual yang jelas tentang konsentrasi pesanan di berbagai wilayah.

Top 5 kota mencakup sekitar [persentase]% dari total pesanan, menunjukkan konsentrasi yang tinggi di urban areas."

---

## BAGIAN 3: TEKNOLOGI & IMPLEMENTASI (45 detik)

**[Scene: Show code snippets atau architecture]**

**Presenter:**
"Dari sisi teknis, dashboard ini dibangun menggunakan:
- Streamlit sebagai framework web
- Plotly untuk visualisasi interaktif
- Pandas untuk data processing
- NumPy untuk komputasi numerik

Semua visualisasi bersifat interaktif, dengan fitur filtering, zooming, dan data export yang memudahkan eksplorasi data lebih lanjut.

Dashboard ini juga telah di-deploy ke Streamlit Cloud dan bisa diakses secara publik melalui URL [sebutkan URL]."

---

## BAGIAN 4: KESIMPULAN (30 detik)

**Presenter:**
"Sebagai kesimpulan, dashboard ini berhasil menjawab keenam pertanyaan bisnis yang kami rumuskan dengan visualisasi yang informatif dan interaktif.

Key findings utama kami adalah:
1. [Kesimpulan Q1]
2. [Kesimpulan Q2]
3. [Kesimpulan Q3]
4. [Kesimpulan Q4]
5. [Kesimpulan Q5]
6. [Kesimpulan Q6]

Dashboard ini dapat digunakan oleh stakeholder e-commerce untuk membuat keputusan bisnis yang data-driven."

---

## CLOSING (15 detik)

**Presenter:**
"Demikian presentasi kami. Terima kasih atas perhatiannya. Kami siap menjawab pertanyaan jika ada.

Repository GitHub dan dokumentasi lengkap dapat diakses melalui link yang kami sertakan dalam submission."

**[Scene: End slide dengan informasi kontak dan links]**

---

## 📝 CATATAN UNTUK RECORDING

### Persiapan:
1. **Test semua fitur dashboard** sebelum recording
2. **Siapkan data dummy** jika ada data sensitif
3. **Bersihkan browser tabs** yang tidak perlu
4. **Set resolution** yang tepat (1920x1080 recommended)
5. **Test audio** sebelum mulai

### During Recording:
1. **Bicara jelas** dan tidak terlalu cepat
2. **Pause sebentar** saat transisi antar section
3. **Zoom in** pada detail penting
4. **Gunakan mouse cursor** untuk menunjuk hal penting
5. **Jangan rush** - quality over speed

### Tools Recording:
- **OBS Studio** (free, professional)
- **Loom** (easy, cloud-based)
- **Zoom** (record meeting)
- **Screen recording built-in** (Mac/Windows)

### Editing Tips:
1. **Cut dead air** dan kesalahan bicara
2. **Add captions** jika diperlukan
3. **Background music** yang subtle (opsional)
4. **Add transitions** antar section
5. **Include title cards** untuk setiap section

### Upload:
- **YouTube**: Set unlisted atau public
- **Google Drive**: Share dengan akses view
- **Format**: MP4 recommended
- **Resolution**: 1080p minimum

---

**Good luck! 🎬🚀**

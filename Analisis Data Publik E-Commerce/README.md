# Analisis Data Publik E-Commerce (Olist Dataset)

Repositori ini berisi proses eksplorasi data (EDA) dan kode *dashboard* interaktif menggunakan Streamlit untuk menganalisis dataset **Brazilian E-Commerce Public Dataset by Olist**. Fokus utama dari analisis ini adalah melihat kontribusi pendapatan tiap kategori produk serta mengevaluasi dampak keterlambatan pengiriman terhadap kepuasan pelanggan.

## Latar Belakang & Pertanyaan Bisnis

Analisis difokuskan untuk menjawab dua pertanyaan utama terkait performa penjualan dan operasional pengiriman:

1. **Performa Kategori Produk (2017 – Agustus 2018):** Kategori produk apa saja yang masuk dalam 5 besar total pendapatan (*revenue*) sekaligus memiliki rata-rata nilai transaksi (*Average Order Value* / AOV) di atas rata-rata keseluruhan (khusus untuk pesanan berstatus `delivered`)?
2. **Dampak Keterlambatan Pengiriman (2017 – 2018):** Seberapa besar pengaruh keterlambatan pengiriman (selisih hari antara tanggal barang diterima pelanggan dengan tanggal estimasi) terhadap munculnya ulasan negatif (`review_score` 1 dan 2) di 5 negara bagian (`customer_state`) dengan jumlah pesanan terbanyak?

## Ringkasan Hasil Analisis

### 1. Top 5 Kategori Produk (Revenue Tertinggi & AOV > Rata-Rata)

Dari keseluruhan data transaksi berstatus `delivered`, rata-rata AOV berada di angka **160,38 BRL**. Terdapat 5 kategori utama yang melampaui rata-rata AOV tersebut dengan perolehan total pendapatan tertinggi:

* **watches_gifts**: Total pendapatan **1.163.465,91 BRL** dari 5.491 pesanan (AOV: **211,89 BRL**).
* **cool_stuff**: Total pendapatan **609.158,00 BRL** dari 3.552 pesanan (AOV: **171,50 BRL**).
* **office_furniture**: Total pendapatan **266.853,43 BRL** dari 1.248 pesanan (AOV: **213,82 BRL**).
* **computers**: Total pendapatan **218.684,14 BRL** dari 177 pesanan (AOV tertinggi sebesar **1.235,50 BRL**).
* **musical_instruments**: Total pendapatan **184.315,74 BRL** dari 611 pesanan (AOV: **301,66 BRL**).

### 2. Pengaruh Keterlambatan Pengiriman terhadap Ulasan Pelanggan

Pada 5 negara bagian dengan volume pesanan tertinggi (**SP, RJ, MG, RS, dan PR**), keterlambatan pengiriman terbukti meningkatkan persentase ulasan negatif (skor 1–2) secara signifikan dibandingkan pengiriman yang tiba tepat waktu:

* **Rio de Janeiro (RJ):** Ulasan negatif naik dari **13,91%** (tepat waktu) menjadi **73,49%** (terlambat).
* **Rio Grande do Sul (RS):** Ulasan negatif naik dari **10,10%** menjadi **65,11%**.
* **Minas Gerais (MG):** Ulasan negatif naik dari **11,21%** menjadi **59,09%**.
* **São Paulo (SP):** Ulasan negatif naik dari **10,76%** (39.574 pesanan) menjadi **54,40%** (1.783 pesanan).
* **Paraná (PR):** Ulasan negatif naik dari **10,91%** menjadi **52,58%**.

## Struktur Direktori

```text
Analisis Data Publik E-Commerce/
├── dashboard/
│   └── Dashboard.py              # Kode aplikasi Streamlit
├── data/                         # Folder penyimpanan dataset CSV
├── Proyek_Analisis_Data.ipynb    # Notebook proses data wrangling, EDA, dan visualisasi
├── requirements.txt              # Daftar library yang digunakan
└── README.md
```

## Cara Menjalankan Dashboard

Untuk menjalankan *dashboard* secara lokal di komputer, ikuti langkah berikut:

1. **Clone repositori ini:**

   ```bash
   git clone https://github.com/username-kamu/Analisis-Data-Publik-E-Commerce.git
   cd "Analisis Data Publik E-Commerce"
   ```

2. **Install library yang dibutuhkan:** Disarankan menggunakan *virtual environment* terlebih dahulu, lalu install seluruh *dependency*:

   ```bash
   pip install -r requirements.txt
   ```

   *(Jika belum ada file `requirements.txt`, jalankan: `pip install pandas numpy matplotlib seaborn streamlit`)*

3. **Jalankan aplikasi Streamlit:**

   ```bash
   streamlit run dashboard/Dashboard.py
   ```

   *(Sesuaikan path perintah di atas jika file `Dashboard.py` berada di luar folder `dashboard/`)*.

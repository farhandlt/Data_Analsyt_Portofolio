# Prediksi Kebutuhan Stock dan Rekomendasi Stock - Toko Warky

Folder ini berisi eksplorasi data, pemodelan forecasting, dan aplikasi dashboard untuk memprediksi kebutuhan stok harian serta menghitung rekomendasi waktu dan jumlah *restock* pada **Aplikasi Toko Warky**.

## Latar Belakang & Logika Pemodelan

Karena data transaksi digital tiap produk punya riwayat penjualan yang berbeda-beda (ada produk baru yang baru laku beberapa hari, ada juga yang sudah berjalan rutin), skrip pemodelan dibagi menjadi 3 pendekatan otomatis sesuai panjang data historis masing-masing produk:

1. **Histori < 7 Hari (`Daily Velocity` + `Rule-Based`)** Menghitung rata-rata penjualan harian sejak produk pertama kali terjual, lalu langsung membandingkannya dengan batas `min_stock` dan `lead_time_days` supplier.
2. **Histori 7–13 Hari (`Simple Exponential Smoothing`)** Memberi bobot lebih besar ke transaksi hari-hari terakhir supaya hasil prediksi tetap stabil dan tidak mudah meleset saat ada lonjakan pembelian sesaat.
3. **Histori >= 14 Hari (`Holt-Winters Triple Exponential Smoothing`)** Setelah data terkumpul minimal 2 minggu penuh, model otomatis membaca pola *level*, *tren*, dan *musiman mingguan* (`seasonal_periods=7`).

### Alur Perhitungan di Dalam Skrip

* **Filter Data:** Hanya menghitung produk aktif (`is_archived == False`) dan transaksi penjualan yang benar-benar selesai (`type == 'sale'` & `status == 'completed'`). Transaksi batal (*void*) dan kulakan (*purchase*) dipisahkan agar angka permintaan tidak bias.
* **Reorder Point (ROP):** Dihitung memakai rumus:

  $$
  \text{ROP} = (\hat{D}_{\text{harian}} \times \text{Lead Time}) + \text{min\_stock}
  $$
* **Simulasi Stok 90 Hari:** Menjalankan simulasi pengurangan stok harian untuk menebak kapan stok menyentuh angka `0` (`est_stockout_date`), kapan harus mulai pesan ke supplier (`rec_restock_date`), dan berapa unit yang perlu dibeli agar stok aman untuk 7 hari ke depan (`suggested_order_qty`).
* **Label Status:** Hasil akhir dikelompokkan ke 4 status prioritas: `RESTOCK_NOW`, `SCHEDULED`, `SAFE`, dan `SAFE_SLOW_MOVING`.

---

## Kegunaan Streamlit dalam Analisis Ini

Notebook dipakai untuk eksperimen dan validasi logika pemodelan, sedangkan **Streamlit** berperan sebagai tampilan antarmuka (*dashboard* interaktif) agar hasil perhitungan prediksi bisa langsung dibaca dan dipakai operasional toko tanpa harus membuka kode Python.

### Output yang Ditampilkan di Dashboard Streamlit

* **Ringkasan Status Stok:** Menampilkan jumlah total produk aktif, berapa SKU yang kritis dan harus dipesan hari ini (`RESTOCK_NOW`), serta berapa yang masuk jadwal pesan berikutnya (`SCHEDULED`).
* **Tabel Rekomendasi Restock:** Daftar lengkap produk berisi sisa stok saat ini, nilai *Reorder Point* (ROP), perkiraan tanggal stok habis, tanggal wajib pesan ke supplier, saran jumlah kulakan, dan jenis model forecasting yang dipakai tiap produk.
* **Grafik Perbandingan & Simulasi Stok:**
  * Grafik perbandingan **Stok Saat Ini vs Reorder Point** untuk memantau produk prioritas yang posisinya sudah mendekati atau di bawah batas aman.
  * Kurva **Simulasi Penurunan Stok 14 Hari ke Depan** untuk melihat proyeksi habisnya stok harian pada produk dengan perputaran cepat (*fast-moving*).
* **Filter & Simulasi Parameter:** Memudahkan pencarian per kategori, supplier, atau status urgensi, sekaligus mengatur ulang jumlah hari *safety buffer* sesuai kebutuhan kulakan.

---

## Dataset yang Digunakan

Data berasal dari hasil ekspor tabel database Supabase Toko Warky (format `.csv`):

* `products_rows.csv` — Data master produk (SKU, nama barang, kategori, stok saat ini, dan batas stok minimum).
* `categories_rows.csv` — Daftar kategori produk.
* `suppliers_rows.csv` — Daftar supplier lengkap dengan lama waktu kirim (`lead_time_days` & `delivery_days`).
* `product_suppliers_rows.csv` — Relasi produk ke supplier utamanya (`is_primary`).
* `transactions_rows.csv` — Catatan waktu, tipe, dan status transaksi.
* `transaction_items_rows.csv` — Rincian barang dan kuantitas di setiap transaksi.
* `stock_movements_rows.csv` — Log mutasi keluar-masuk stok.

---

## Cara Menjalankan

### 1. Install Library

Pastikan Python sudah terpasang di perangkat, lalu masuk ke folder ini dan install library yang dipakai:

```bash
cd "Prediksi Kebutuhan Stock dan Rekomendasi Stock"
pip install pandas numpy matplotlib statsmodels jupyter streamlit
```

### 2. Menjalankan Jupyter Notebook

Pastikan seluruh file `.csv` berada dalam satu folder yang sama dengan file `.ipynb`:

```bash
jupyter notebook
```

Buka file `prediksi_stok_toko_warky.ipynb` di browser, lalu jalankan semua cell (**Run All**) untuk melihat ringkasan penjualan, tabel rekomendasi *restock*, grafik perbandingan stok vs ROP, dan simulasi uji coba Holt-Winters.

### 3. Menjalankan Aplikasi Streamlit

Pastikan file aplikasi Streamlit (misalnya `app.py`) berada di folder yang sama dengan file dataset `.csv`, lalu jalankan perintah berikut:

```bash
streamlit run app.py
```

*(Sesuaikan `app.py` dengan nama file Python Streamlit yang Anda buat).*

Setelah berjalan, halaman dashboard akan otomatis terbuka di browser lewat alamat `http://localhost:8501`.

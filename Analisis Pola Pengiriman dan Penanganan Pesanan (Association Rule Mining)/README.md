# Association Rule Mining (ARM) — Optimasi Efisiensi Pengiriman dan Penanganan Pesanan

Studi kasus analisis pola keterkaitan antarbarang (*item co-occurrence*) pada data transaksi pengiriman untuk mengoptimalkan efisiensi penanganan pesanan, *warehouse slotting*, dan strategi *bundling* produk dengan membandingkan performa algoritma **Apriori** dan **ECLAT**.

---

## 📌 Latar Belakang & Tujuan Proyek

Dalam operasional rantai pasok dan distribusi, pesanan pelanggan sering kali terdiri dari beberapa item yang dibeli secara bersamaan dalam satu transaksi. Tanpa pemetaan pola asosiasi produk, proses pengambilan barang di gudang (*order picking*) dan pengemasan berisiko memakan waktu lebih lama akibat jarak antar-SKU yang berjauhan.

Proyek ini bertujuan untuk:

1. Mengidentifikasi kombinasi item yang sering muncul bersamaan dalam satu transaksi (`Order_ID`).
2. Menyaring dan mengevaluasi aturan asosiasi berkorelasi positif (`Lift > 1.0`) menggunakan metrik **Support**, **Confidence**, dan **Lift**.
3. Membandingkan akurasi hasil serta efisiensi komputasi (waktu eksekusi dan puncak penggunaan memori) antara algoritma **Apriori** (*horizontal search*) dan **ECLAT** (*vertical TID-set intersection*).
4. Menguji stabilitas aturan melalui analisis sensitivitas parameter `min_support`.

---

## 📂 Struktur Repository

```text
├── Dataset_FinalReport_ARM.csv          # Dataset mentah transaksi pembelian (38.765 baris)
├── Final_Report_ARM.ipynb               # Notebook utama pipeline analisis, komparasi & visualisasi
└── README.md                            # Dokumentasi proyek
```

---

## 📊 Ringkasan Dataset & Pra-Pemrosesan

* **Dataset Awal (`Dataset_FinalReport_ARM.csv`)**: Terdiri dari **38.765 baris** dan **3 kolom** (`Member_number`, `Date`, `itemDescription`) dengan **0 missing values**.
* **Pembersihan & Standardisasi Data**:
  * Normalisasi teks nama barang (*lowercase* & *trim whitespace*).
  * Standardisasi format tanggal campuran (`DD-MM-YYYY` dan `D/M/YYYY`) menjadi `YYYY-MM-DD`.
  * Penghapusan **759 baris duplikat eksak** (1,96%), menyisakan **38.006 baris bersih**.
* **Pembentukan Proksi Transaksi (`Order_ID`)**:
  * Menggabungkan `Member_number` + `Date_clean` menghasilkan **14.963 transaksi unik** dengan **167 jenis SKU**.
  * Rata-rata ukuran keranjang: **2,54 item per pesanan** (Min: 1, Maks: 10).
* **Transformasi Matriks**: Dikonversi menjadi matriks *One-Hot Encoded* berdimensi `14.963 × 167` untuk pemodelan.

---

## ⚙️ Alur Analisis (`Final_Report_ARM.ipynb`)

1. **Setup Environment & Import Libraries**: Menonaktifkan *deprecation warning* dan memuat pustaka `pandas`, `numpy`, `matplotlib`, `seaborn`, `mlxtend`, serta modul pengukuran performa (`time`, `tracemalloc`).
2. **Data Understanding & EDA**: Inspeksi tipe data, statistik deskriptif, serta audit kualitas data (*missing values* & duplikasi).
3. **Data Pre-Processing & Structuring**: Deduplikasi transaksi, pembuatan proksi `Order_ID`, pengelompokan *basket*, dan *One-Hot Encoding* via `TransactionEncoder`.
4. **Implementasi Model ARM (`min_support = 0.001`, `min_confidence = 0.10`)**:
   * **Apriori**: Menggunakan `mlxtend.frequent_patterns.apriori` berbasis pencarian horizontal (*breadth-first*).
   * **ECLAT**: Implementasi *custom depth-first search* berbasis irisan himpunan ID transaksi vertikal (*TID-set intersection*).
5. **Evaluasi Kualitas Rules & Uji Sensitivitas**:
   * Eliminasi aturan dengan korelasi netral/negatif (`Lift <= 1.0`) untuk mempertahankan hanya aturan yang valid secara operasional (`Lift > 1.0`).
   * Pengujian stabilitas model pada variasi nilai `min_support`: `0.001` (0,10%), `0.002` (0,20%), dan `0.005` (0,50%).
6. **Komparasi & Visualisasi**:
   * *Scatter plot* sebaran *Support (%)* vs *Confidence (%)* dengan gradasi warna *Lift* beserta anotasi Top 3 *rules*.
   * Grafik batang perbandingan waktu eksekusi (detik) dan puncak konsumsi memori (KB) antara Apriori dan ECLAT.

---

## 📈 Hasil Utama & Perbandingan Algoritma

### 1. Performa Komputasi & Konsistensi Output (`min_support = 0.001`, `min_confidence = 0.10`)

| Metrik Evaluasi | Algoritma Apriori | Algoritma ECLAT |
| :--- | :---: | :---: |
| **Jumlah Frequent Itemsets** | 750 | 750 |
| **Total Association Rules** | 130 | 130 |
| **Positive Rules (`Lift > 1.0`)** | 37 | 37 |
| **Rata-rata Support Rules** | 0,2945% | 0,2945% |
| **Rata-rata Confidence Rules** | 12,59% | 12,59% |
| **Rata-rata Lift (Semua Rules)** | 0,9474 | 0,9474 |
| **Rata-rata Lift (Positive Rules)** | 1,2385 | 1,2385 |
| **Lift Maksimum** | 2,1829 | 2,1829 |
| **Waktu Eksekusi** | 0,8723 detik | **0,2035 detik (4,29x lebih cepat)** |
| **Puncak Penggunaan Memori** | 483.656,40 KB | **2.946,39 KB (\~99,4% lebih hemat)** |

* **Kesimpulan Komparasi**: Kedua algoritma menghasilkan **100% himpunan aturan yang identik**, namun **ECLAT jauh lebih unggul dalam efisiensi komputasi** karena tidak perlu memindai ulang matriks biner horizontal secara berulang.

### 2. Top 5 Positive Association Rules (Berdasarkan Nilai Lift)

| Antecedents | Consequents | Support (%) | Confidence (%) | Lift |
| :--- | :--- | :---: | :---: | :---: |
| `whole milk, yogurt` | `sausage` | 0,15% | 13,17% | **2,1829** |
| `sausage, whole milk` | `yogurt` | 0,15% | 16,42% | **1,9118** |
| `sausage, yogurt` | `whole milk` | 0,15% | 25,58% | **1,6199** |
| `flour` | `tropical fruit` | 0,11% | 10,96% | **1,6171** |
| `processed cheese` | `root vegetables` | 0,11% | 10,53% | **1,5130** |

### 3. Ringkasan Uji Sensitivitas `min_support`

* **`0.001` (0,10%)**: Menghasilkan 750 *frequent itemsets*, 130 *rules*, dan **37 *positive rules*** (`Max Lift = 2,1829`; ECLAT **8,12x** lebih cepat).
* **`0.002` (0,20%)**: Menghasilkan 330 *frequent itemsets*, 61 *rules*, dan **7 *positive rules*** (`Max Lift = 1,1161`; ECLAT **5,03x** lebih cepat).
* **`0.005` (0,50%)**: Menghasilkan 126 *frequent itemsets*, 19 *rules*, dan **1 *positive rule*** (`frankfurter → other vegetables`, `Max Lift = 1,1161`; ECLAT **3,24x** lebih cepat).

---

## 💡 Rekomendasi Operasional

1. **Penataan Tata Letak Gudang (*Warehouse Slotting*)**: Menempatkan item dengan korelasi tinggi—seperti klaster produk segar/dingin (`whole milk`, `yogurt`, `sausage`) serta pasangan `rolls/buns` dan `processed cheese`—pada zona penyimpanan yang berdekatan untuk memangkas jarak tempuh *picker*.
2. **Paket *Pre-Bundling* & Pengemasan**: Membuat paket siap kirim (*pre-packed bundles*) untuk kombinasi item dengan *Lift* dan *Confidence* tertinggi guna mempercepat proses *packing* saat lonjakan pesanan.
3. **Adopsi ECLAT untuk Skala Produksi**: Menggunakan algoritma ECLAT pada sistem analitik gudang karena konsumsi memorinya sangat ringan (\~2,9 MB dibanding \~483 MB pada Apriori) sehingga lebih skalabel saat volume transaksi meningkat.

---

## 🚀 Cara Menjalankan Proyek

1. Pastikan Python 3.8+ sudah terpasang bersama pustaka yang dibutuhkan:

   ```bash
   pip install pandas numpy matplotlib seaborn mlxtend openpyxl jupyter
   ```
2. Pastikan file `Dataset_FinalReport_ARM.csv` berada pada direktori yang sama dengan `Final_Report_ARM.ipynb` (atau unggah file tersebut saat diminta jika menjalankan di Google Colab).
3. Buka dan jalankan seluruh sel secara berurutan pada `Final_Report_ARM.ipynb`.
# Tracking Penjualan Sembako

File Excel ini dipakai buat nyatet dan mantau penjualan harian toko sembako. Isinya lumayan lengkap, mulai dari daftar barang, rekap transaksi harian, sampai hitungan untung-rugi per transaksi.

## Isi File

Di dalam workbook `Tracking Penjualan Sembako.xlsx`, datanya dibagi jadi beberapa bagian utama:

* **Ringkasan / Dashboard**: Nampilin angka-angka penting kayak total omzet, total modal, bersihnya (profit), sama jumlah transaksi yang masuk.
* **Data Transaksi**: Tempat nyatet barang apa aja yang laku tiap harinya. Udah pake rumus otomatis buat ngitung total harga jual, total modal, dan selisih keuntungannya.
* **Master Barang / Stok**: Daftar item sembako yang dijual (beras, minyak goreng, gula, telur, mie instan, dll) lengkap sama harga modal dan harga jualnya.
* **Analisis & Grafik**: Visualisasi sederhana buat ngeliat produk mana yang paling laris atau hari apa yang penjualannya paling ramai.

## Struktur Kolom Utama (Data Transaksi)

Secara garis besar, pencatatan transaksinya pakai kolom-kolom berikut:

* `Tanggal` & `ID Transaksi`
* `Nama Barang` & `Kategori` (Beras, Minyak, Bumbu, dll)
* `Qty` (Jumlah barang yang dibeli)
* `Harga Modal` & `Harga Jual`
* `Total Penjualan` & `Profit` (Otomatis keitung dari selisih jual dan modal)
* `Metode Pembayaran` (Cash / Transfer / QRIS)

## Cara Pakai

1. Pastikan daftar harga terbaru udah dimasukin di sheet master barang biar rumusnya jalan.
2. Tiap ada barang keluar, tinggal input tanggal, nama barang, sama jumlah (`Qty`)-nya di tabel transaksi.
3. Kolom total dan profit bakal keisi otomatis, dan rekap di halaman depan bakal ikut ke-update.

## Visualisasi Dashboard
<img width="973" height="655" alt="Screenshot 2026-12-11 154431" src="https://github.com/user-attachments/assets/4523689d-0336-4f8b-8ccd-75c662adcbc2" />

*Catatan: Jangan lupa backup file secara berkala sebelum ngubah rumus di kolom total atau bagian ringkasan.*

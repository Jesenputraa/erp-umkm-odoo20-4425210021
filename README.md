# SOLESTEP ERP

## Sistem ERP UMKM Toko Sepatu

SOLESTEP ERP merupakan aplikasi Enterprise Resource Planning (ERP) sederhana yang dirancang untuk membantu pengelolaan operasional UMKM toko sepatu. Sistem ini menggunakan Python dan SQLite dengan mengacu pada struktur modul Odoo 20 Enterprise Edition.

## Modul Utama

1. **Website** – Menampilkan katalog produk dan menerima pesanan pelanggan.
2. **Sales** – Mengelola pesanan dan penjualan produk.
3. **Purchase** – Mengelola pembelian barang dari supplier.
4. **Inventory** – Mengelola persediaan dan pergerakan stok.
5. **Accounting** – Mengelola invoice, pembayaran, dan pencatatan transaksi.

## Teknologi

- Python
- SQLite
- Lovable
- GitHub

## Struktur Database

Database menggunakan SQLite dengan sembilan tabel utama.

Relasi utama:
- `res_partner` menyimpan data pelanggan dan supplier.
- `product_product` menyimpan data produk sepatu.
- `sale_order` terhubung dengan `res_partner`.
- `sale_order_line` terhubung dengan `sale_order` dan `product_product`.
- `purchase_order` terhubung dengan `res_partner`.
- `purchase_order_line` terhubung dengan `purchase_order` dan `product_product`.
- `stock_picking` dan `stock_move` mengelola pergerakan stok.
- `account_move` menyimpan dokumen akuntansi dan terhubung dengan `res_partner`.

**Primary Key (PK):** Menggunakan kolom `id` pada setiap tabel untuk membedakan setiap data.

**Foreign Key (FK):** Digunakan untuk menghubungkan tabel berdasarkan relasi antar data, seperti pelanggan, produk, pesanan, persediaan, dan akuntansi.

## Cara Menjalankan

Pastikan Python sudah terinstal, kemudian jalankan perintah:

```bash
python erp_umkm_odoo20.py
```

## Pengembang

Nama: Gregorius Jason Putra Arfieno  
NIM: 4425210021  
Studi Kasus: UMKM Toko Sepatu SOLESTEP ERP

## Alur Kerja Sistem

Sistem SOLESTEP ERP memiliki alur kerja yang menghubungkan beberapa modul utama, yaitu:

1. **Website:** Menampilkan katalog produk sepatu yang tersedia untuk pelanggan.
2. **Sales:** Mengelola pesanan pelanggan mulai dari pembuatan pesanan hingga konfirmasi penjualan.
3. **Purchase:** Mengelola pembelian barang dari vendor hingga proses penerimaan barang.
4. **Inventory:** Memantau jumlah stok barang. Stok akan berkurang ketika terjadi penjualan dan bertambah ketika barang dari pembelian diterima.
5. **Accounting:** Mencatat transaksi penjualan dan pembelian serta menampilkan ringkasan pemasukan dan pengeluaran.

## Relasi Antar Tabel

Database SOLESTEP ERP menggunakan relasi Primary Key (PK) dan Foreign Key (FK) untuk menghubungkan data antar tabel.

- `res_partner` terhubung dengan transaksi pelanggan dan vendor.
- `product_product` terhubung dengan detail penjualan dan pembelian.
- `sale_order` terhubung dengan `sale_order_line`.
- `purchase_order` terhubung dengan `purchase_order_line`.
- `stock_picking` terhubung dengan `stock_move`.
- `account_move` digunakan untuk mencatat transaksi keuangan.

## Status Pengembangan

SOLESTEP ERP dikembangkan menggunakan Python dan SQLite dengan mengacu pada konsep modul ERP Odoo 20 Enterprise Edition. Sistem ini dibuat sebagai simulasi ERP untuk membantu pengelolaan aktivitas operasional toko sepatu.
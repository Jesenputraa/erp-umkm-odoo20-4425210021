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
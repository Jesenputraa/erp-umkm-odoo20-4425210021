"""
SOLESTEP ERP - UMKM TOKO SEPATU
Backend ERP menggunakan Python dan SQLite.
Struktur database mengacu pada Odoo 20 Enterprise Edition.

Cara menjalankan:
python erp_umkm_odoo20.py
"""

import sqlite3
from pathlib import Path
from datetime import datetime


# ==================================================
# 1. KONFIGURASI DATABASE
# ==================================================

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "database"
DB_DIR.mkdir(exist_ok=True)

DB_PATH = DB_DIR / "sole_step_erp.db"


def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# ==================================================
# 2. MEMBUAT 9 TABEL DATABASE
# ==================================================

def create_tables():

    schema = [

        # MASTER DATA PELANGGAN DAN SUPPLIER
        """
        CREATE TABLE IF NOT EXISTS res_partner (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            address TEXT,
            partner_type TEXT NOT NULL
        )
        """,

        # MASTER DATA PRODUK
        """
        CREATE TABLE IF NOT EXISTS product_product (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            sale_price REAL NOT NULL,
            purchase_price REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 0,
            size TEXT,
            website_published INTEGER DEFAULT 1
        )
        """,

        # SALES ORDER
        """
        CREATE TABLE IF NOT EXISTS sale_order (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            partner_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            status TEXT DEFAULT 'Quotation',
            total REAL DEFAULT 0,
            FOREIGN KEY (partner_id)
                REFERENCES res_partner(id)
        )
        """,

        # SALES ORDER LINE
        """
        CREATE TABLE IF NOT EXISTS sale_order_line (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            price_unit REAL NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (order_id)
                REFERENCES sale_order(id),
            FOREIGN KEY (product_id)
                REFERENCES product_product(id)
        )
        """,

        # PURCHASE ORDER
        """
        CREATE TABLE IF NOT EXISTS purchase_order (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            partner_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            status TEXT DEFAULT 'RFQ',
            total REAL DEFAULT 0,
            FOREIGN KEY (partner_id)
                REFERENCES res_partner(id)
        )
        """,

        # PURCHASE ORDER LINE
        """
        CREATE TABLE IF NOT EXISTS purchase_order_line (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            price_unit REAL NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (order_id)
                REFERENCES purchase_order(id),
            FOREIGN KEY (product_id)
                REFERENCES product_product(id)
        )
        """,

        # STOCK PICKING
        """
        CREATE TABLE IF NOT EXISTS stock_picking (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reference TEXT NOT NULL,
            picking_type TEXT NOT NULL,
            status TEXT DEFAULT 'Done',
            created_at TEXT NOT NULL
        )
        """,

        # STOCK MOVE
        """
        CREATE TABLE IF NOT EXISTS stock_move (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            picking_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            movement_type TEXT NOT NULL,
            FOREIGN KEY (picking_id)
                REFERENCES stock_picking(id),
            FOREIGN KEY (product_id)
                REFERENCES product_product(id)
        )
        """,

        # ACCOUNTING
        """
        CREATE TABLE IF NOT EXISTS account_move (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            partner_id INTEGER NOT NULL,
            reference TEXT NOT NULL,
            move_type TEXT NOT NULL,
            amount REAL NOT NULL,
            status TEXT DEFAULT 'Draft',
            created_at TEXT NOT NULL,
            FOREIGN KEY (partner_id)
                REFERENCES res_partner(id)
        )
        """
    ]

    with connect_db() as conn:
        for statement in schema:
            conn.execute(statement)

    print("Database SOLESTEP ERP berhasil dibuat.")
    print("Seluruh 9 tabel utama berhasil disiapkan.")


# ==================================================
# 3. MASTER DATA
# ==================================================

def add_partner(name, phone="", address="",
                partner_type="Customer"):

    with connect_db() as conn:

        cursor = conn.execute(
            """
            INSERT INTO res_partner
            (name, phone, address, partner_type)
            VALUES (?, ?, ?, ?)
            """,
            (name, phone, address, partner_type)
        )

        return cursor.lastrowid


def add_product(name, category, sale_price,
                purchase_price, stock=0,
                size="39-44", website_published=1):

    with connect_db() as conn:

        cursor = conn.execute(
            """
            INSERT INTO product_product
            (
                name,
                category,
                sale_price,
                purchase_price,
                stock,
                size,
                website_published
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                name,
                category,
                sale_price,
                purchase_price,
                stock,
                size,
                website_published
            )
        )

        return cursor.lastrowid


def seed_initial_data():

    with connect_db() as conn:

        product_count = conn.execute(
            "SELECT COUNT(*) FROM product_product"
        ).fetchone()[0]

        if product_count == 0:

            products = [
                ("Sneakers Casual", "Sneakers",
                 350000, 220000, 20, "39-44", 1),

                ("Running Shoes", "Running",
                 450000, 300000, 15, "39-44", 1),

                ("Formal Shoes", "Formal",
                 400000, 250000, 12, "39-44", 1),

                ("Slip On Shoes", "Slip On",
                 250000, 150000, 18, "38-44", 1),

                ("High Top Sneakers", "High Top",
                 500000, 330000, 10, "39-44", 1)
            ]

            conn.executemany(
                """
                INSERT INTO product_product
                (
                    name, category, sale_price,
                    purchase_price, stock, size,
                    website_published
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                products
            )

        partner_count = conn.execute(
            "SELECT COUNT(*) FROM res_partner"
        ).fetchone()[0]

        if partner_count == 0:

            partners = [
                (
                    "Pelanggan Umum",
                    "081234567890",
                    "Bandung",
                    "Customer"
                ),
                (
                    "PT Sepatu Nusantara",
                    "082233445566",
                    "Jakarta",
                    "Vendor"
                ),
                (
                    "CV Fashion Footwear",
                    "085677889900",
                    "Bandung",
                    "Vendor"
                )
            ]

            conn.executemany(
                """
                INSERT INTO res_partner
                (name, phone, address, partner_type)
                VALUES (?, ?, ?, ?)
                """,
                partners
            )


# ==================================================
# 4. WEBSITE
# ==================================================

def get_website_products():

    with connect_db() as conn:

        return conn.execute(
            """
            SELECT *
            FROM product_product
            WHERE website_published = 1
            ORDER BY name
            """
        ).fetchall()


def show_products():

    print("\n===== KATALOG WEBSITE SOLESTEP =====")

    for product in get_website_products():

        print(
            f"ID: {product['id']} | "
            f"{product['name']} | "
            f"Harga: Rp{product['sale_price']:,.0f} | "
            f"Stok: {product['stock']} | "
            f"Ukuran: {product['size']}"
        )


# ==================================================
# 5. SALES
# ==================================================

def create_sales_order(partner_id, items):

    if not items:
        raise ValueError("Pesanan tidak boleh kosong.")

    with connect_db() as conn:

        partner = conn.execute(
            """
            SELECT id FROM res_partner
            WHERE id = ?
            AND partner_type IN ('Customer', 'Both')
            """,
            (partner_id,)
        ).fetchone()

        if not partner:
            raise ValueError("Pelanggan tidak ditemukan.")

        total = 0
        lines = []

        for product_id, quantity in items:

            if quantity <= 0:
                raise ValueError("Jumlah produk harus lebih dari nol.")

            product = conn.execute(
                """
                SELECT * FROM product_product
                WHERE id = ?
                """,
                (product_id,)
            ).fetchone()

            if not product:
                raise ValueError("Produk tidak ditemukan.")

            price = product["sale_price"]
            subtotal = price * quantity

            total += subtotal

            lines.append(
                (product_id, quantity, price, subtotal)
            )

        cursor = conn.execute(
            """
            INSERT INTO sale_order
            (partner_id, order_date, status, total)
            VALUES (?, ?, 'Quotation', ?)
            """,
            (
                partner_id,
                datetime.now().isoformat(timespec="seconds"),
                total
            )
        )

        order_id = cursor.lastrowid

        conn.executemany(
            """
            INSERT INTO sale_order_line
            (
                order_id, product_id,
                quantity, price_unit, subtotal
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (
                    order_id,
                    product_id,
                    quantity,
                    price,
                    subtotal
                )
                for product_id, quantity, price, subtotal in lines
            ]
        )

        return order_id


def confirm_sales_order(order_id):

    with connect_db() as conn:

        order = conn.execute(
            "SELECT * FROM sale_order WHERE id = ?",
            (order_id,)
        ).fetchone()

        if not order:
            raise ValueError("Sales Order tidak ditemukan.")

        if order["status"] != "Quotation":
            raise ValueError("Status pesanan bukan Quotation.")

        lines = conn.execute(
            """
            SELECT * FROM sale_order_line
            WHERE order_id = ?
            """,
            (order_id,)
        ).fetchall()

        # CEK STOK SEBELUM TRANSAKSI
        for line in lines:

            product = conn.execute(
                """
                SELECT * FROM product_product
                WHERE id = ?
                """,
                (line["product_id"],)
            ).fetchone()

            if product["stock"] < line["quantity"]:

                raise ValueError(
                    f"Stok {product['name']} tidak mencukupi."
                )

        now = datetime.now().isoformat(timespec="seconds")

        cursor = conn.execute(
            """
            INSERT INTO stock_picking
            (reference, picking_type, status, created_at)
            VALUES (?, 'OUT', 'Done', ?)
            """,
            (f"SO-{order_id}", now)
        )

        picking_id = cursor.lastrowid

        for line in lines:

            conn.execute(
                """
                UPDATE product_product
                SET stock = stock - ?
                WHERE id = ?
                """,
                (
                    line["quantity"],
                    line["product_id"]
                )
            )

            conn.execute(
                """
                INSERT INTO stock_move
                (
                    picking_id,
                    product_id,
                    quantity,
                    movement_type
                )
                VALUES (?, ?, ?, 'OUT')
                """,
                (
                    picking_id,
                    line["product_id"],
                    line["quantity"]
                )
            )

        conn.execute(
            """
            UPDATE sale_order
            SET status = 'Delivered'
            WHERE id = ?
            """,
            (order_id,)
        )

        conn.execute(
            """
            INSERT INTO account_move
            (
                partner_id,
                reference,
                move_type,
                amount,
                status,
                created_at
            )
            VALUES (?, ?, 'Customer Invoice', ?, 'Posted', ?)
            """,
            (
                order["partner_id"],
                f"SO-{order_id}",
                order["total"],
                now
            )
        )


def list_sales_orders():

    with connect_db() as conn:

        return conn.execute(
            """
            SELECT
                sale_order.id,
                res_partner.name AS customer,
                sale_order.order_date,
                sale_order.status,
                sale_order.total
            FROM sale_order
            JOIN res_partner
            ON sale_order.partner_id = res_partner.id
            ORDER BY sale_order.id DESC
            """
        ).fetchall()


def show_sales():

    print("\n===== SALES ORDER =====")

    for order in list_sales_orders():

        print(
            f"SO-{order['id']} | "
            f"{order['customer']} | "
            f"{order['status']} | "
            f"Rp{order['total']:,.0f}"
        )


# ==================================================
# 6. PURCHASE
# ==================================================

def create_purchase_order(vendor_id, items):

    if not items:
        raise ValueError("Pembelian tidak boleh kosong.")

    with connect_db() as conn:

        vendor = conn.execute(
            """
            SELECT id FROM res_partner
            WHERE id = ?
            AND partner_type IN ('Vendor', 'Both')
            """,
            (vendor_id,)
        ).fetchone()

        if not vendor:
            raise ValueError("Supplier tidak ditemukan.")

        total = 0
        lines = []

        for product_id, quantity in items:

            if quantity <= 0:
                raise ValueError("Jumlah harus lebih dari nol.")

            product = conn.execute(
                """
                SELECT * FROM product_product
                WHERE id = ?
                """,
                (product_id,)
            ).fetchone()

            if not product:
                raise ValueError("Produk tidak ditemukan.")

            price = product["purchase_price"]
            subtotal = price * quantity

            total += subtotal

            lines.append(
                (product_id, quantity, price, subtotal)
            )

        cursor = conn.execute(
            """
            INSERT INTO purchase_order
            (partner_id, order_date, status, total)
            VALUES (?, ?, 'RFQ', ?)
            """,
            (
                vendor_id,
                datetime.now().isoformat(timespec="seconds"),
                total
            )
        )

        order_id = cursor.lastrowid

        conn.executemany(
            """
            INSERT INTO purchase_order_line
            (
                order_id,
                product_id,
                quantity,
                price_unit,
                subtotal
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (
                    order_id,
                    product_id,
                    quantity,
                    price,
                    subtotal
                )
                for product_id, quantity, price, subtotal in lines
            ]
        )

        return order_id


def confirm_purchase_order(order_id):

    with connect_db() as conn:

        order = conn.execute(
            """
            SELECT * FROM purchase_order
            WHERE id = ?
            """,
            (order_id,)
        ).fetchone()

        if not order:
            raise ValueError("Purchase Order tidak ditemukan.")

        if order["status"] != "RFQ":
            raise ValueError("Status pesanan bukan RFQ.")

        conn.execute(
            """
            UPDATE purchase_order
            SET status = 'Purchase Order'
            WHERE id = ?
            """,
            (order_id,)
        )


def receive_purchase_order(order_id):

    with connect_db() as conn:

        order = conn.execute(
            """
            SELECT * FROM purchase_order
            WHERE id = ?
            """,
            (order_id,)
        ).fetchone()

        if not order:
            raise ValueError("Purchase Order tidak ditemukan.")

        if order["status"] != "Purchase Order":
            raise ValueError(
                "Purchase Order harus dikonfirmasi terlebih dahulu."
            )

        lines = conn.execute(
            """
            SELECT * FROM purchase_order_line
            WHERE order_id = ?
            """,
            (order_id,)
        ).fetchall()

        now = datetime.now().isoformat(timespec="seconds")

        cursor = conn.execute(
            """
            INSERT INTO stock_picking
            (reference, picking_type, status, created_at)
            VALUES (?, 'IN', 'Done', ?)
            """,
            (f"PO-{order_id}", now)
        )

        picking_id = cursor.lastrowid

        for line in lines:

            conn.execute(
                """
                UPDATE product_product
                SET stock = stock + ?
                WHERE id = ?
                """,
                (
                    line["quantity"],
                    line["product_id"]
                )
            )

            conn.execute(
                """
                INSERT INTO stock_move
                (
                    picking_id,
                    product_id,
                    quantity,
                    movement_type
                )
                VALUES (?, ?, ?, 'IN')
                """,
                (
                    picking_id,
                    line["product_id"],
                    line["quantity"]
                )
            )

        conn.execute(
            """
            UPDATE purchase_order
            SET status = 'Received'
            WHERE id = ?
            """,
            (order_id,)
        )

        conn.execute(
            """
            INSERT INTO account_move
            (
                partner_id,
                reference,
                move_type,
                amount,
                status,
                created_at
            )
            VALUES (?, ?, 'Vendor Bill', ?, 'Posted', ?)
            """,
            (
                order["partner_id"],
                f"PO-{order_id}",
                order["total"],
                now
            )
        )


def list_purchase_orders():

    with connect_db() as conn:

        return conn.execute(
            """
            SELECT
                purchase_order.id,
                res_partner.name AS vendor,
                purchase_order.order_date,
                purchase_order.status,
                purchase_order.total
            FROM purchase_order
            JOIN res_partner
            ON purchase_order.partner_id = res_partner.id
            ORDER BY purchase_order.id DESC
            """
        ).fetchall()


def show_purchases():

    print("\n===== PURCHASE ORDER =====")

    for order in list_purchase_orders():

        print(
            f"PO-{order['id']} | "
            f"{order['vendor']} | "
            f"{order['status']} | "
            f"Rp{order['total']:,.0f}"
        )


# ==================================================
# 7. INVENTORY
# ==================================================

def list_inventory():

    with connect_db() as conn:

        return conn.execute(
            """
            SELECT * FROM product_product
            ORDER BY name
            """
        ).fetchall()


def show_inventory():

    print("\n===== INVENTORY SOLESTEP =====")

    for product in list_inventory():

        print(
            f"ID {product['id']} | "
            f"{product['name']} | "
            f"Stok: {product['stock']} pasang"
        )


def get_stock_moves():

    with connect_db() as conn:

        return conn.execute(
            """
            SELECT
                stock_move.id,
                stock_picking.reference,
                stock_move.movement_type,
                product_product.name AS product,
                stock_move.quantity,
                stock_picking.created_at
            FROM stock_move
            JOIN stock_picking
            ON stock_move.picking_id = stock_picking.id
            JOIN product_product
            ON stock_move.product_id = product_product.id
            ORDER BY stock_move.id DESC
            """
        ).fetchall()


def show_stock_moves():

    print("\n===== RIWAYAT PERGERAKAN STOK =====")

    for move in get_stock_moves():

        print(
            f"{move['reference']} | "
            f"{move['product']} | "
            f"{move['movement_type']} | "
            f"Jumlah: {move['quantity']}"
        )


# ==================================================
# 8. ACCOUNTING
# ==================================================

def list_account_moves():

    with connect_db() as conn:

        return conn.execute(
            """
            SELECT
                account_move.id,
                res_partner.name AS partner,
                account_move.reference,
                account_move.move_type,
                account_move.amount,
                account_move.status,
                account_move.created_at
            FROM account_move
            JOIN res_partner
            ON account_move.partner_id = res_partner.id
            ORDER BY account_move.id DESC
            """
        ).fetchall()


def pay_invoice(invoice_id):

    with connect_db() as conn:

        invoice = conn.execute(
            """
            SELECT * FROM account_move
            WHERE id = ?
            """,
            (invoice_id,)
        ).fetchone()

        if not invoice:
            raise ValueError("Dokumen akuntansi tidak ditemukan.")

        if invoice["status"] != "Posted":
            raise ValueError(
                "Dokumen harus berstatus Posted sebelum dibayar."
            )

        conn.execute(
            """
            UPDATE account_move
            SET status = 'Paid'
            WHERE id = ?
            """,
            (invoice_id,)
        )


def profit_loss_summary():

    with connect_db() as conn:

        income = conn.execute(
            """
            SELECT COALESCE(SUM(amount), 0)
            FROM account_move
            WHERE move_type = 'Customer Invoice'
            AND status IN ('Posted', 'Paid')
            """
        ).fetchone()[0]

        expense = conn.execute(
            """
            SELECT COALESCE(SUM(amount), 0)
            FROM account_move
            WHERE move_type = 'Vendor Bill'
            AND status IN ('Posted', 'Paid')
            """
        ).fetchone()[0]

    return {
        "pendapatan": income,
        "pengeluaran": expense,
        "laba_rugi": income - expense
    }


def show_accounting():

    print("\n===== ACCOUNTING =====")

    for move in list_account_moves():

        print(
            f"ID {move['id']} | "
            f"{move['reference']} | "
            f"{move['move_type']} | "
            f"Rp{move['amount']:,.0f} | "
            f"{move['status']}"
        )

    summary = profit_loss_summary()

    print("\n===== RINGKASAN LABA RUGI =====")
    print(f"Pendapatan  : Rp{summary['pendapatan']:,.0f}")
    print(f"Pengeluaran : Rp{summary['pengeluaran']:,.0f}")
    print(f"Laba/Rugi   : Rp{summary['laba_rugi']:,.0f}")


# ==================================================
# 9. DATA PELANGGAN DAN SUPPLIER
# ==================================================

def show_partners():

    with connect_db() as conn:

        partners = conn.execute(
            """
            SELECT * FROM res_partner
            ORDER BY id
            """
        ).fetchall()

    print("\n===== DATA PELANGGAN DAN SUPPLIER =====")

    for partner in partners:

        print(
            f"ID {partner['id']} | "
            f"{partner['name']} | "
            f"{partner['partner_type']} | "
            f"{partner['phone']}"
        )


# ==================================================
# 10. SIMULASI TRANSAKSI OTOMATIS
# ==================================================

def run_demo():

    with connect_db() as conn:

        existing = conn.execute(
            """
            SELECT COUNT(*)
            FROM sale_order
            WHERE status = 'Delivered'
            """
        ).fetchone()[0]

        if existing > 0:

            print(
                "Simulasi penjualan sudah pernah dijalankan."
            )
            return

    # PEMBELIAN 5 PASANG SEPATU
    po_id = create_purchase_order(
        2,
        [(1, 5)]
    )

    confirm_purchase_order(po_id)
    receive_purchase_order(po_id)

    # PENJUALAN 2 PASANG SEPATU
    so_id = create_sales_order(
        1,
        [(1, 2)]
    )

    confirm_sales_order(so_id)

    print("\nSimulasi transaksi berhasil.")
    print(f"Purchase Order: PO-{po_id}")
    print(f"Sales Order: SO-{so_id}")


# ==================================================
# 11. MENU UTAMA
# ==================================================

def main():

    create_tables()
    seed_initial_data()

    while True:

        print("\n" + "=" * 50)
        print("          SOLESTEP ERP - MENU UTAMA")
        print("=" * 50)

        print("1. Lihat katalog Website")
        print("2. Data pelanggan dan supplier")
        print("3. Lihat Sales Order")
        print("4. Buat Sales Order")
        print("5. Konfirmasi Sales Order")
        print("6. Lihat Purchase Order")
        print("7. Buat Purchase Order")
        print("8. Konfirmasi Purchase Order")
        print("9. Terima barang Purchase Order")
        print("10. Lihat Inventory")
        print("11. Riwayat pergerakan stok")
        print("12. Lihat Accounting")
        print("13. Bayar Invoice")
        print("14. Jalankan simulasi transaksi")
        print("0. Keluar")

        choice = input("\nPilih menu: ").strip()

        try:

            if choice == "1":

                show_products()

            elif choice == "2":

                show_partners()

            elif choice == "3":

                show_sales()

            elif choice == "4":

                show_partners()

                partner_id = int(
                    input("Masukkan ID pelanggan: ")
                )

                show_products()

                product_id = int(
                    input("Masukkan ID produk: ")
                )

                quantity = int(
                    input("Masukkan jumlah: ")
                )

                order_id = create_sales_order(
                    partner_id,
                    [(product_id, quantity)]
                )

                print(
                    f"Quotation berhasil dibuat: SO-{order_id}"
                )

            elif choice == "5":

                show_sales()

                order_id = int(
                    input("Masukkan ID Sales Order: ")
                )

                confirm_sales_order(order_id)

                print(
                    "Sales Order berhasil dikonfirmasi."
                )

            elif choice == "6":

                show_purchases()

            elif choice == "7":

                show_partners()

                vendor_id = int(
                    input("Masukkan ID supplier: ")
                )

                show_products()

                product_id = int(
                    input("Masukkan ID produk: ")
                )

                quantity = int(
                    input("Masukkan jumlah pembelian: ")
                )

                order_id = create_purchase_order(
                    vendor_id,
                    [(product_id, quantity)]
                )

                print(
                    f"RFQ berhasil dibuat: PO-{order_id}"
                )

            elif choice == "8":

                show_purchases()

                order_id = int(
                    input("Masukkan ID Purchase Order: ")
                )

                confirm_purchase_order(order_id)

                print(
                    "Purchase Order berhasil dikonfirmasi."
                )

            elif choice == "9":

                show_purchases()

                order_id = int(
                    input("Masukkan ID Purchase Order: ")
                )

                receive_purchase_order(order_id)

                print(
                    "Barang berhasil diterima dan stok bertambah."
                )

            elif choice == "10":

                show_inventory()

            elif choice == "11":

                show_stock_moves()

            elif choice == "12":

                show_accounting()

            elif choice == "13":

                show_accounting()

                invoice_id = int(
                    input("Masukkan ID dokumen: ")
                )

                pay_invoice(invoice_id)

                print(
                    "Status dokumen berhasil diubah menjadi Paid."
                )

            elif choice == "14":

                run_demo()

            elif choice == "0":

                print(
                    "Terima kasih telah menggunakan SOLESTEP ERP."
                )

                break

            else:

                print("Pilihan tidak tersedia.")

        except (ValueError, sqlite3.Error) as error:

            print(f"Transaksi gagal: {error}")


# ==================================================
# 12. MENJALANKAN PROGRAM
# ==================================================

if __name__ == "__main__":

    main()
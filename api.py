
from flask import Flask, jsonify, request
from flask_cors import CORS
import erp_umkm_odoo20 as erp

app = Flask(__name__)
CORS(app)


def error_response(error, status=400):
    return jsonify({"success": False, "error": str(error)}), status


# ==================================================
# HOME
# ==================================================

@app.route("/api", methods=["GET"])
def home():
    return jsonify({
        "message": "SOLESTEP ERP API aktif",
        "status": "success"
    })


# ==================================================
# MASTER DATA
# ==================================================

@app.route("/api/partners", methods=["GET"])
def partners():
    with erp.connect_db() as conn:
        data = conn.execute("""
            SELECT id, name, phone, address, partner_type
            FROM res_partner
            ORDER BY name
        """).fetchall()

    return jsonify([dict(item) for item in data])


# ==================================================
# WEBSITE
# ==================================================

@app.route("/api/products", methods=["GET"])
def products():
    data = erp.get_website_products()

    return jsonify([
        {
            "id": item["id"],
            "name": item["name"],
            "category": item["category"],
            "price": float(item["sale_price"]),
            "purchase_price": float(item["purchase_price"]),
            "stock": item["stock"],
            "size": item["size"]
        }
        for item in data
    ])


# ==================================================
# SALES
# ==================================================

@app.route("/api/sales-orders", methods=["GET"])
def sales_orders():
    data = erp.list_sales_orders()

    return jsonify([
        {
            "id": item["id"],
            "customer": item["customer"],
            "partner": item["customer"],
            "order_date": item["order_date"],
            "status": item["status"],
            "total": float(item["total"])
        }
        for item in data
    ])


@app.route("/api/sales-orders", methods=["POST"])
def create_sales():
    data = request.get_json(silent=True) or {}

    try:
        partner_id = int(data["partner_id"])
        items = [
            (int(item["product_id"]), int(item["quantity"]))
            for item in data["items"]
        ]

        order_id = erp.create_sales_order(partner_id, items)

        return jsonify({
            "success": True,
            "message": "Sales Order berhasil dibuat",
            "order_id": order_id,
            "status": "Quotation"
        }), 201

    except (KeyError, TypeError, ValueError) as error:
        return error_response(error)


@app.route("/api/sales-orders/<int:order_id>/confirm", methods=["POST"])
def confirm_sales(order_id):
    try:
        erp.confirm_sales_order(order_id)

        return jsonify({
            "success": True,
            "message": "Pesanan berhasil dikonfirmasi",
            "order_id": order_id,
            "status": "Delivered"
        })

    except ValueError as error:
        return error_response(error)


# ==================================================
# PURCHASE
# ==================================================

@app.route("/api/purchase-orders", methods=["GET"])
def purchase_orders():
    data = erp.list_purchase_orders()

    return jsonify([
        {
            "id": item["id"],
            "vendor": item["vendor"],
            "partner": item["vendor"],
            "order_date": item["order_date"],
            "status": item["status"],
            "total": float(item["total"])
        }
        for item in data
    ])


@app.route("/api/purchase-orders", methods=["POST"])
def create_purchase():
    data = request.get_json(silent=True) or {}

    try:
        vendor_id = int(data["partner_id"])
        items = [
            (int(item["product_id"]), int(item["quantity"]))
            for item in data["items"]
        ]

        order_id = erp.create_purchase_order(vendor_id, items)

        return jsonify({
            "success": True,
            "message": "RFQ berhasil dibuat",
            "order_id": order_id,
            "status": "RFQ"
        }), 201

    except (KeyError, TypeError, ValueError) as error:
        return error_response(error)


@app.route("/api/purchase-orders/<int:order_id>/confirm", methods=["POST"])
def confirm_purchase(order_id):
    try:
        erp.confirm_purchase_order(order_id)

        return jsonify({
            "success": True,
            "message": "Purchase Order berhasil dikonfirmasi",
            "order_id": order_id,
            "status": "Purchase Order"
        })

    except ValueError as error:
        return error_response(error)


@app.route("/api/purchase-orders/<int:order_id>/receive", methods=["POST"])
def receive_purchase(order_id):
    try:
        erp.receive_purchase_order(order_id)

        return jsonify({
            "success": True,
            "message": "Barang berhasil diterima",
            "order_id": order_id,
            "status": "Received"
        })

    except ValueError as error:
        return error_response(error)


# ==================================================
# INVENTORY
# ==================================================

@app.route("/api/inventory", methods=["GET"])
def inventory():
    data = erp.list_inventory()

    return jsonify([
        {
            "id": item["id"],
            "name": item["name"],
            "category": item["category"],
            "sale_price": float(item["sale_price"]),
            "purchase_price": float(item["purchase_price"]),
            "stock": item["stock"],
            "size": item["size"]
        }
        for item in data
    ])


@app.route("/api/stock-moves", methods=["GET"])
def stock_moves():
    data = erp.get_stock_moves()
    return jsonify([dict(item) for item in data])


# ==================================================
# ACCOUNTING
# ==================================================

@app.route("/api/accounting", methods=["GET"])
def accounting():
    data = erp.list_account_moves()
    return jsonify([dict(item) for item in data])


@app.route("/api/accounting/summary", methods=["GET"])
def accounting_summary():
    data = erp.profit_loss_summary()

    return jsonify({
        "pendapatan": float(data["pendapatan"]),
        "pengeluaran": float(data["pengeluaran"]),
        "laba_rugi": float(data["laba_rugi"])
    })


@app.route("/api/accounting/<int:invoice_id>/pay", methods=["POST"])
def pay_accounting_invoice(invoice_id):
    try:
        erp.pay_invoice(invoice_id)

        return jsonify({
            "success": True,
            "message": "Pembayaran berhasil diproses",
            "invoice_id": invoice_id,
            "status": "Paid"
        })

    except ValueError as error:
        return error_response(error)


# ==================================================
# MENJALANKAN API
# ==================================================

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )

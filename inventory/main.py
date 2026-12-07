import os

from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "dev")

STOCK = {
    "A100": {"name": "Paper Towels", "qty": 120, "reorder_at": 40},
    "B200": {"name": "Laundry Detergent", "qty": 25, "reorder_at": 30},
    "C300": {"name": "Rice 10lb", "qty": 8, "reorder_at": 20},
    "D400": {"name": "Water 24pk", "qty": 200, "reorder_at": 60},
}


@app.route("/version")
def version():
    return jsonify(version=VERSION)


@app.route("/stock/<sku>")
def stock(sku):
    item = STOCK.get(sku)
    if not item:
        return jsonify(error="SKU not found"), 404
    return jsonify(sku=sku, low=item["qty"] < item["reorder_at"], **item)


@app.route("/low-stock")
def low_stock():
    low = {s: i for s, i in STOCK.items() if i["qty"] < i["reorder_at"]}
    return jsonify(count=len(low), items=low)
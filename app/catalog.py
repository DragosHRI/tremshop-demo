from flask import Blueprint, jsonify, request

from app.db import get_conn

bp = Blueprint("catalog", __name__, url_prefix="/catalog")


@bp.route("/search")
def search_products():
    term = request.args.get("q", "")
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, name, price FROM products WHERE name LIKE '%" + term + "%' ORDER BY name"
    )
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return jsonify(rows)


@bp.route("/product/<int:product_id>")
def get_product(product_id):
    conn = get_conn()
    row = conn.execute(
        "SELECT id, name, price, description FROM products WHERE id = ?", (product_id,)
    ).fetchone()
    conn.close()
    return jsonify(dict(row) if row else {})

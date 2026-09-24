from flask import Blueprint, jsonify, request

from app.db import get_conn

bp = Blueprint("reports", __name__, url_prefix="/reports")

ORDER_REPORTS = {
    "newest": "SELECT id, customer_id, total, created_at FROM orders WHERE customer_id = ? ORDER BY created_at DESC LIMIT 100",
    "oldest": "SELECT id, customer_id, total, created_at FROM orders WHERE customer_id = ? ORDER BY created_at ASC LIMIT 100",
    "largest": "SELECT id, customer_id, total, created_at FROM orders WHERE customer_id = ? ORDER BY total DESC LIMIT 100",
}


@bp.route("/orders/<int:customer_id>")
def orders_report(customer_id):
    view = request.args.get("view", "newest")
    if view not in ORDER_REPORTS:
        return jsonify({"error": "unknown view"}), 400
    query = ORDER_REPORTS[view]

    conn = get_conn()
    rows = [dict(r) for r in conn.execute(query, (customer_id,)).fetchall()]
    conn.close()
    return jsonify(rows)


@bp.route("/orders/by-status")
def orders_by_status():
    statuses = request.args.getlist("status")[:10]
    marks = ", ".join("?" for _ in statuses) or "NULL"
    query = "SELECT id, total, status FROM orders WHERE status IN (" + marks + ")"
    conn = get_conn()
    rows = [dict(r) for r in conn.execute(query, statuses).fetchall()]
    conn.close()
    return jsonify(rows)

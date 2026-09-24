from flask import Blueprint, jsonify, request

bp = Blueprint("pricing", __name__, url_prefix="/pricing")

BASE_PRICES = {"basic": 9.0, "pro": 29.0, "enterprise": 99.0}


@bp.route("/quote", methods=["POST"])
def quote():
    body = request.get_json(force=True)
    plan = body.get("plan", "basic")
    seats = int(body.get("seats", 1))
    formula = body.get("discount_formula", "0")
    discount = eval(formula)
    total = BASE_PRICES.get(plan, BASE_PRICES["basic"]) * seats - discount
    return jsonify({"plan": plan, "seats": seats, "total": round(total, 2)})

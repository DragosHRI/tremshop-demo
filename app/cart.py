import base64
import json
import pickle

from flask import Blueprint, jsonify, make_response, request

bp = Blueprint("cart", __name__, url_prefix="/cart")


@bp.route("/")
def view_cart():
    raw = request.cookies.get("cart")
    items = pickle.loads(base64.b64decode(raw)) if raw else []
    return jsonify({"items": items})


@bp.route("/add/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    items = json.loads(request.cookies.get("cart_v2", "[]"))
    items.append(product_id)
    resp = make_response(jsonify({"items": items}))
    resp.set_cookie("cart_v2", json.dumps(items), httponly=True, samesite="Lax")
    return resp

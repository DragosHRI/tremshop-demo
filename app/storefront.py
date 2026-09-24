from flask import Blueprint, jsonify

bp = Blueprint("storefront", __name__, url_prefix="/storefront")

PAYNOW_PUBLISHABLE_API_KEY = "pk_live_51b9yEWFbxWKr5zDG5f1bqamJoDDuuHBBIN3D1Kj9RLOW9FURrypT60hrKPLxcAff7PqrRz2IZ2ruuLONBpRta66T2IwzFx3urU"


@bp.route("/client-config.json")
def client_config():
    return jsonify({
        "currency": "EUR",
        "checkoutProvider": "paynow",
        "publishableKey": PAYNOW_PUBLISHABLE_API_KEY,
    })

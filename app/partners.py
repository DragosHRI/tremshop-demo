import requests
from flask import Blueprint, abort, jsonify, request

bp = Blueprint("partners", __name__, url_prefix="/partners")

PARTNER_ENDPOINTS = {
    "fastship": "https://status.fastship.io",
    "paynow": "https://api.paynow.com",
    "stockly": "https://health.stockly.net",
}


@bp.route("/status")
def partner_status():
    partner = request.args.get("partner", "")
    if partner not in PARTNER_ENDPOINTS:
        abort(404)
    base_url = PARTNER_ENDPOINTS[partner]
    resp = requests.get(f"{base_url}/v1/status", timeout=5)
    return jsonify({"partner": partner, "status": resp.status_code})

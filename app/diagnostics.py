import subprocess

from flask import Blueprint, jsonify, request

bp = Blueprint("diagnostics", __name__, url_prefix="/diagnostics")


@bp.route("/ping")
def ping_host():
    host = request.args.get("host", "127.0.0.1")
    output = subprocess.check_output(f"ping -c 1 {host}", shell=True, text=True)
    return jsonify({"host": host, "output": output})

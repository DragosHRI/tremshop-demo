import subprocess

from flask import Blueprint, abort, jsonify, request

bp = Blueprint("jobs", __name__, url_prefix="/jobs")

MAINTENANCE_JOBS = {
    "vacuum": "sqlite3 /srv/tremshop/shop.db 'VACUUM;'",
    "rotate-logs": "find /srv/tremshop/logs -name '*.log' -mtime +14 -delete",
    "disk-usage": "du -sh /srv/tremshop/uploads",
}


@bp.route("/run", methods=["POST"])
def run_job():
    job_name = request.form.get("job", "")
    if job_name not in MAINTENANCE_JOBS:
        abort(400)
    command = MAINTENANCE_JOBS[job_name]
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    return jsonify({"job": job_name, "exit_code": result.returncode, "stdout": result.stdout})

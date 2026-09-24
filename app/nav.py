from flask import Blueprint, redirect, request

bp = Blueprint("nav", __name__)

LANDING_PAGES = {
    "cart": "/cart/",
    "orders": "/reports/orders/by-status",
    "catalog": "/catalog/search",
}


@bp.route("/go")
def go():
    destination = LANDING_PAGES.get(request.args.get("to", ""), "/")
    return redirect(destination)


@bp.route("/after-login")
def after_login():
    next_page = request.args.get("next", "")
    if next_page not in LANDING_PAGES.values():
        next_page = "/"
    return redirect(next_page)

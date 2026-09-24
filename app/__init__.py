from flask import Flask

from app.config import Settings


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Settings)

    from app.catalog import bp as catalog_bp
    from app.diagnostics import bp as diagnostics_bp
    from app.pricing import bp as pricing_bp
    from app.cart import bp as cart_bp
    from app.reports import bp as reports_bp
    from app.jobs import bp as jobs_bp
    from app.partners import bp as partners_bp
    from app.accounts import bp as accounts_bp
    from app.storefront import bp as storefront_bp
    from app.nav import bp as nav_bp

    for blueprint in (catalog_bp, diagnostics_bp, pricing_bp, cart_bp,
                      reports_bp, jobs_bp, partners_bp, accounts_bp,
                      storefront_bp, nav_bp):
        app.register_blueprint(blueprint)
    return app

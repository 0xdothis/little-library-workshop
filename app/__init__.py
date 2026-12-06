"""Little Library: a tiny Flask app for tracking borrowed books."""

from flask import Flask

from .data import load_seed_data
from .library import Library


def create_app(books=None, members=None):
    app = Flask(__name__)
    app.secret_key = "dev-only-secret"  # needed for flash messages

    if books is None and members is None:
        books, members = load_seed_data()
    app.library = Library(books, members)

    from .routes import api
    from .web import web

    app.register_blueprint(api, url_prefix="/api")
    app.register_blueprint(web)
    return app

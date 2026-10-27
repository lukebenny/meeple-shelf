"""Meeple Shelf: entry point for the Flask app."""
import os
from pathlib import Path

from flask import Flask

import db

# Project root (the folder that holds code/ and data/).
BASE = Path(__file__).resolve().parent.parent


def create_app():
    """App factory so tests can build the app with a throwaway database."""
    app = Flask(__name__)
    # DB_PATH can be overridden (tests, containers); this is the default.
    app.config["DB_PATH"] = os.environ.get("DB_PATH", str(BASE / "instance" / "meeple.db"))

    # Create the table and load the starter games on startup.
    db.init_db(app.config["DB_PATH"])
    db.seed_if_empty(app.config["DB_PATH"], BASE / "data" / "seed_games.json")

    @app.route("/")
    def shelf():
        # Temporary page; the real shelf page comes later.
        return "<h1>Meeple Shelf</h1>"

    return app


if __name__ == "__main__":
    # "::" listens on IPv6 and IPv4, which port forwarding on rlogin needs.
    create_app().run(host="::", port=5000)
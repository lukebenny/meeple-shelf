"""Meeple Shelf: entry point for the Flask app."""
import os
from pathlib import Path

from flask import Flask, render_template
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
        # Read every game from SQLite and let the template draw the cards.
        with db.get_connection(app.config["DB_PATH"]) as conn:
            games = db.all_games(conn)
        return render_template("shelf.html", games=games)

    return app


if __name__ == "__main__":
    # "::" listens on IPv6 and IPv4, which port forwarding on rlogin needs.
    create_app().run(host="::", port=5000)
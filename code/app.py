"""Meeple Shelf: entry point for the Flask app."""
from flask import Flask


def create_app():
    """App factory so tests can build the app with a throwaway database."""
    app = Flask(__name__)

    @app.route("/")
    def shelf():
        # Temporary page; the real shelf page comes later.
        return "<h1>Meeple Shelf</h1>"

    return app


if __name__ == "__main__":
    # "::" listens on IPv6 and IPv4, which port forwarding on rlogin needs.
    create_app().run(host="::", port=5000)
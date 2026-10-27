"""Meeple Shelf: entry point for the Flask app."""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def shelf():
    # Temporary page; the real shelf page comes later.
    return "<h1>Meeple Shelf</h1>"


if __name__ == "__main__":
    # "::" listens on IPv6 and IPv4, which port forwarding on rlogin needs.
    app.run(host="::", port=5000)
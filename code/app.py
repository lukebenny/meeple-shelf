# As a Hokie, I will conduct myself with honor and integrity at all times. I will not lie,
# cheat, or steal, nor will I accept the actions of those who do.
#
# During the preparation of this assignment, Luke Benny used Claude in writing the
# code,tests and documentation in this project. After using this tool, I reviewed and edited
# the content as needed to ensure its accuracy and take full responsibility for the content
# in relation to grading.

"""Meeple Shelf: entry point for the Flask app."""
import os
from pathlib import Path

from flask import Flask, abort, flash, redirect, render_template, request, url_for

import db
from validation import validate_game
from validation import validate_pick

# Project root (the folder that holds code/ and data/).
BASE = Path(__file__).resolve().parent.parent


def create_app():
    """App factory so tests can build the app with a throwaway database."""
    app = Flask(__name__)
    # Needed for flash messages. A real secret is set in deployment via SECRET_KEY.
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-me")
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

    @app.route("/games/<int:game_id>")
    def game_detail(game_id):
        with db.get_connection(app.config["DB_PATH"]) as conn:
            game = db.get_game(conn, game_id)
        if game is None:
            abort(404)  # unknown id gives a "not found" page instead of a crash
        return render_template("game.html", game=game)

    @app.route("/add", methods=["GET", "POST"])
    def add_game():
        if request.method == "POST":
            clean, errors = validate_game(request.form)
            if errors:
                # Show the form again with what the visitor typed and the messages.
                return render_template("add.html", values=request.form, errors=errors,
                                       difficulties=db.DIFFICULTIES), 400
            # Valid input: save it, say so, and jump to the new game's page.
            with db.get_connection(app.config["DB_PATH"]) as conn:
                new_id = db.insert_game(conn, clean)
            flash(f"Added {clean['title']} to your shelf!")
            return redirect(url_for("game_detail", game_id=new_id))
        return render_template("add.html", values={}, errors={}, difficulties=db.DIFFICULTIES)
    @app.route("/about")
    def about():
        return render_template("about.html")

    @app.errorhandler(404)
    def not_found(_):
        # Show our friendly page (with the right 404 status) for unknown URLs.
        return render_template("404.html"), 404
        
    @app.route("/picker")
    def picker():
        # GET (not POST) so a result page is just a link you can bookmark or share.
        if not request.args:
            return render_template("picker.html", values={}, errors={}, picks=None,
                                   difficulties=db.DIFFICULTIES)
        clean, errors = validate_pick(request.args)
        if errors:
            return render_template("picker.html", values=request.args, errors=errors, picks=None,
                                   difficulties=db.DIFFICULTIES), 400
        with db.get_connection(app.config["DB_PATH"]) as conn:
            picks = db.find_games(conn, clean["players"], clean["minutes"], clean["difficulty"])
        return render_template("picker.html", values=request.args, errors={}, picks=picks,
                               difficulties=db.DIFFICULTIES)
    return app




if __name__ == "__main__":
    # "::" listens on IPv6 and IPv4, which port forwarding on rlogin needs.
    create_app().run(host="::", port=5000)
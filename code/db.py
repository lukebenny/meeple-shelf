# As a Hokie, I will conduct myself with honor and integrity at all times. I will not lie,
# cheat, or steal, nor will I accept the actions of those who do.
#
# During the preparation of this assignment, Luke Benny used Claude in writing the
# code,tests and documentation in this project. After using this tool, I reviewed and edited
# the content as needed to ensure its accuracy and take full responsibility for the content
# in relation to grading.

"""Database helpers for Meeple Shelf (SQLite via the standard library)."""
import json
import sqlite3
from pathlib import Path

# Valid difficulty labels, also used to build the form's dropdown.
DIFFICULTIES = ["Easy", "Medium", "Hard"]

# One row per game on the shelf. CHECK rules stop bad numbers at the database level.
SCHEMA = """
CREATE TABLE IF NOT EXISTS games (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    title        TEXT    NOT NULL,
    min_players  INTEGER NOT NULL CHECK (min_players >= 1),
    max_players  INTEGER NOT NULL CHECK (max_players >= min_players),
    play_minutes INTEGER NOT NULL CHECK (play_minutes > 0),
    difficulty   TEXT    NOT NULL,
    notes        TEXT    NOT NULL DEFAULT '',
    created_at   TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

def get_connection(db_path):
    """Open a connection whose rows can be read by column name."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(db_path):
    """Create the table if needed (safe to run on every start)."""
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    with get_connection(db_path) as conn:
        conn.executescript(SCHEMA)

def insert_game(conn, g):
    """Insert one game using a parameterized query (the ? marks stop SQL injection)."""
    cur = conn.execute(
        "INSERT INTO games (title, min_players, max_players, play_minutes, difficulty, notes) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (g["title"], g["min_players"], g["max_players"], g["play_minutes"], g["difficulty"], g.get("notes", "")),
    )
    return cur.lastrowid

def seed_if_empty(db_path, seed_file):
    """Load starter games once, so a fresh container never shows an empty shelf."""
    with get_connection(db_path) as conn:
        count = conn.execute("SELECT COUNT(*) FROM games").fetchone()[0]
        if count:
            return
        for g in json.loads(Path(seed_file).read_text(encoding="utf-8")):
            insert_game(conn, g)       

def all_games(conn):
    """Return every game, sorted by title ignoring upper/lower case."""
    return conn.execute("SELECT * FROM games ORDER BY title COLLATE NOCASE").fetchall()

def get_game(conn, game_id):
    """Return one game by id, or None if it doesn't exist."""
    return conn.execute("SELECT * FROM games WHERE id = ?", (game_id,)).fetchone()

def find_games(conn, players, minutes, difficulty=None):
    """Games that fit the group size and time limit, in random order (for the Game Night Picker)."""
    sql = ("SELECT * FROM games "
           "WHERE min_players <= ? AND max_players >= ? AND play_minutes <= ?")
    params = [players, players, minutes]
    if difficulty:
        sql += " AND difficulty = ?"
        params.append(difficulty)
    # ORDER BY RANDOM() gives a different set each time; LIMIT 3 keeps the answer short.
    sql += " ORDER BY RANDOM() LIMIT 3"
    return conn.execute(sql, params).fetchall()
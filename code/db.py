"""Database helpers for Meeple Shelf (SQLite via the standard library)."""
import sqlite3
from pathlib import Path

# Valid difficulty labels, also used to build the form's dropdown.
DIFFICULTIES = ["Easy", "Medium", "Hard"]
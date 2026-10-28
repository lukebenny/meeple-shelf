# Meeple Shelf

A playful, accessible board game collection tracker built for the Software Engineering unit project.

## Overview and purpose
Meeple Shelf keeps a shelf of the board games you own: how many people can play, how long a game takes, how hard it is, and notes. Visitors can browse the shelf, open a game's page, and add a new game.

Pages: **Shelf** (`/`), **Game detail** (`/games/<id>`), **Add a game** (`/add`) and **About** (`/about`).

Data stored in SQLite (`games` table): title, minimum and maximum players, play minutes, difficulty, notes and the date added.

Planned for Week 10: the **Game Night Picker**, which suggests games from the shelf by group size, time and mood.

## Technologies
Python 3.12, Flask, Jinja2 templates, SQLite (the built-in `sqlite3` module), HTML, CSS, pytest, and Docker (Podman on rlogin).

## Folder structure
| Folder | Contents |
|---|---|
| `code/` | Flask app (`app.py`), database helpers (`db.py`), form validation (`validation.py`), templates and CSS |
| `data/` | `seed_games.json`, the starter games loaded on first run |
| `tests/` | pytest suite, saved results (`test_results.txt`) and a manual checklist |
| `docs/` | Supporting screenshots and documentation |
| `report/` | Home of the final report (Week 10) |
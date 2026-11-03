# As a Hokie, I will conduct myself with honor and integrity at all times. I will not lie,
# cheat, or steal, nor will I accept the actions of those who do.
#
# During the preparation of this assignment, Luke Benny used Claude in writing the
# code,tests and documentation in this project. After using this tool, I reviewed and edited
# the content as needed to ensure its accuracy and take full responsibility for the content
# in relation to grading.

"""Server-side checks for the Add Game form. Returns (clean_values, errors)."""
from db import DIFFICULTIES


def _to_int(raw):
    """Turn form text into an int, or None if it isn't a whole number."""
    try:
        return int(raw)
    except (TypeError, ValueError):
        return None


def validate_game(form):
    errors = {}
    title = (form.get("title") or "").strip()
    notes = (form.get("notes") or "").strip()
    min_p = _to_int(form.get("min_players"))
    max_p = _to_int(form.get("max_players"))
    minutes = _to_int(form.get("play_minutes"))
    difficulty = form.get("difficulty")

    if not title:
        errors["title"] = "Please enter a title."
    elif len(title) > 80:
        errors["title"] = "Title must be 80 characters or fewer."
    if min_p is None or not 1 <= min_p <= 20:
        errors["min_players"] = "Enter a minimum between 1 and 20."
    if max_p is None or not 1 <= max_p <= 20:
        errors["max_players"] = "Enter a maximum between 1 and 20."
    elif min_p is not None and max_p < min_p:
        errors["max_players"] = "Maximum players cannot be less than the minimum."
    if minutes is None or not 1 <= minutes <= 600:
        errors["play_minutes"] = "Enter play time in minutes (1-600)."
    if difficulty not in DIFFICULTIES:
        errors["difficulty"] = "Choose Easy, Medium or Hard."
    if len(notes) > 500:
        errors["notes"] = "Notes must be 500 characters or fewer."

    clean = {"title": title, "min_players": min_p, "max_players": max_p,
             "play_minutes": minutes, "difficulty": difficulty, "notes": notes}
    return clean, errors

def validate_pick(args):
    """Check the Game Night Picker inputs. Returns (clean_values, errors)."""
    errors = {}
    players = _to_int(args.get("players"))
    minutes = _to_int(args.get("minutes"))
    difficulty = args.get("difficulty") or ""   # empty means "any difficulty"

    if players is None or not 1 <= players <= 20:
        errors["players"] = "Enter a group size between 1 and 20."
    if minutes is None or not 1 <= minutes <= 600:
        errors["minutes"] = "Enter the minutes you have (1-600)."
    if difficulty and difficulty not in DIFFICULTIES:
        errors["difficulty"] = "Choose Easy, Medium, Hard or any."

    return {"players": players, "minutes": minutes, "difficulty": difficulty}, errors
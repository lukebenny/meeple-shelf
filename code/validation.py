"""Server-side checks for the Add Game form. Returns (clean_values, errors)."""


def _to_int(raw):
    """Turn form text into an int, or None if it isn't a whole number."""
    try:
        return int(raw)
    except (TypeError, ValueError):
        return None


def validate_game(form):
    errors = {}
    title = (form.get("title") or "").strip()

    if not title:
        errors["title"] = "Please enter a title."
    elif len(title) > 80:
        errors["title"] = "Title must be 80 characters or fewer."

    clean = {"title": title}
    return clean, errors
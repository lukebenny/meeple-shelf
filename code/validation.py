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
    min_p = _to_int(form.get("min_players"))
    max_p = _to_int(form.get("max_players"))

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

    clean = {"title": title, "min_players": min_p, "max_players": max_p}
    return clean, errors
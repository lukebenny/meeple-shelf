# As a Hokie, I will conduct myself with honor and integrity at all times. I will not lie,
# cheat, or steal, nor will I accept the actions of those who do.
#
# During the preparation of this assignment, Luke Benny used Claude in writing the
# code,tests and documentation in this project. After using this tool, I reviewed and edited
# the content as needed to ensure its accuracy and take full responsibility for the content
# in relation to grading.

"""Automated checks for Meeple Shelf. Run with: python -m pytest tests"""
import sys
from pathlib import Path

import pytest

# Make the code/ folder importable.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
from app import create_app  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Each test gets its own empty database file, seeded from data/seed_games.json.
    monkeypatch.setenv("DB_PATH", str(tmp_path / "test.db"))
    return create_app().test_client()


def test_shelf_shows_seeded_games(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Catan" in response.data
    assert b"10 games" in response.data

def test_detail_page_and_404(client):
    assert b"Players" in client.get("/games/1").data
    assert client.get("/games/9999").status_code == 404

def valid_form(**changes):
    form = {"title": "Sushi Go", "min_players": "2", "max_players": "5",
            "play_minutes": "15", "difficulty": "Easy", "notes": "Pass the plates."}
    form.update(changes)
    return form


def test_add_game_saves_and_redirects(client):
    response = client.post("/add", data=valid_form(), follow_redirects=True)
    assert response.status_code == 200
    assert b"Sushi Go" in response.data
    assert b"Sushi Go" in client.get("/").data


@pytest.mark.parametrize("bad", [
    {"title": ""}, {"min_players": "0"}, {"min_players": "abc"},
    {"min_players": "4", "max_players": "2"}, {"play_minutes": "-5"}, {"difficulty": "Impossible"},
])
def test_invalid_input_is_rejected(client, bad):
    response = client.post("/add", data=valid_form(**bad))
    assert response.status_code == 400
    assert b"error-summary" in response.data

def test_notes_html_is_escaped(client):
    # Visitor text must show as plain text, never run as HTML.
    client.post("/add", data=valid_form(notes="<script>alert(1)</script>"), follow_redirects=True)
    assert b"<script>alert(1)</script>" not in client.get("/games/11").data


def test_form_labels_and_page_language(client):
    html = client.get("/add").data.decode()
    assert '<html lang="en">' in html
    for field in ["title", "min_players", "max_players", "play_minutes", "difficulty"]:
        assert f'for="{field}"' in html  # every control has a label


def test_about_page(client):
    assert client.get("/about").status_code == 200

def test_picker_form_loads(client):
    assert client.get("/picker").status_code == 200


def test_picker_returns_games_that_fit(client):
    response = client.get("/picker?players=4&minutes=60&difficulty=")
    assert response.status_code == 200
    assert b"Tonight" in response.data


def test_picker_rejects_bad_input(client):
    response = client.get("/picker?players=x&minutes=60&difficulty=")
    assert response.status_code == 400
    assert b"error-summary" in response.data


def test_picker_says_when_nothing_fits(client):
    response = client.get("/picker?players=15&minutes=10&difficulty=")
    assert b"No games on your shelf fit" in response.data
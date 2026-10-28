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
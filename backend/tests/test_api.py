import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from database import get_db
from main import app


@pytest.fixture
def client():
    mock_db = MagicMock()
    mock_db.scalars.return_value.all.return_value = []
    mock_db.scalar.return_value = None

    def override_get_db():
        yield mock_db

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_health_check(client):
    response = client.get("/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "timestamp" in data


def test_contact_validation_short_name(client):
    response = client.post("/v1/contact", json={
        "full_name": "A",
        "email": "test@example.com",
        "service_interest": "mobile_app",
        "message": "This is a valid test message for validation.",
    })
    assert response.status_code == 422


def test_contact_validation_invalid_email(client):
    response = client.post("/v1/contact", json={
        "full_name": "Test User",
        "email": "not-an-email",
        "service_interest": "mobile_app",
        "message": "This is a valid test message for validation.",
    })
    assert response.status_code == 422


def test_contact_validation_short_message(client):
    response = client.post("/v1/contact", json={
        "full_name": "Test User",
        "email": "test@example.com",
        "service_interest": "mobile_app",
        "message": "short",
    })
    assert response.status_code == 422


def test_honeypot_silent_success(client):
    response = client.post("/v1/contact", json={
        "full_name": "Bot User",
        "email": "bot@example.com",
        "service_interest": "other",
        "message": "This is a spam message from a bot.",
        "website": "http://spam.com",
    })
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


def test_portfolio_list_empty_or_data(client):
    response = client.get("/v1/portfolio")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_portfolio_not_found(client):
    response = client.get("/v1/portfolio/nonexistent-project-slug")
    assert response.status_code == 404

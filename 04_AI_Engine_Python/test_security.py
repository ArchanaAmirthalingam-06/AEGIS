
import pytest

from fastapi.testclient import TestClient

import security
from main import app


# ==========================================
# TEST CLIENT FIXTURE
# ==========================================

@pytest.fixture
def client(monkeypatch):

    # Use a temporary test key.
    # Never use the real .env key in automated tests.

    monkeypatch.setattr(
        security,
        "API_KEY",
        "test-secret-key"
    )

    with TestClient(app) as test_client:

        yield test_client


# ==========================================
# TEST 1: MISSING API KEY
# ==========================================

def test_audit_list_rejects_missing_api_key(client):

    response = client.get("/audit/events")

    assert response.status_code == 401

    assert response.json()["detail"] == "API key is missing"


# ==========================================
# TEST 2: INVALID API KEY
# ==========================================

def test_audit_list_rejects_invalid_api_key(client):

    response = client.get(
        "/audit/events",
        headers={
            "X-API-Key": "wrong-key"
        }
    )

    assert response.status_code == 403

    assert response.json()["detail"] == "Invalid API key"


# ==========================================
# TEST 3: VALID API KEY
# ==========================================

def test_audit_list_accepts_valid_api_key(client):

    response = client.get(
        "/audit/events",
        headers={
            "X-API-Key": "test-secret-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "count" in data
    assert "returned" in data
    assert "events" in data


# ==========================================
# TEST 4: INDIVIDUAL EVENT - MISSING KEY
# ==========================================

def test_single_audit_event_rejects_missing_api_key(client):

    audit_id = "d4028630-7cc8-45e1-bbac-1e84a72ca89d"

    response = client.get(
        f"/audit/events/{audit_id}"
    )

    assert response.status_code == 401

    assert response.json()["detail"] == "API key is missing"


# ==========================================
# TEST 5: INDIVIDUAL EVENT - VALID KEY
# ==========================================

def test_single_audit_event_accepts_valid_api_key(client):

    audit_id = "d4028630-7cc8-45e1-bbac-1e84a72ca89d"

    response = client.get(
        f"/audit/events/{audit_id}",
        headers={
            "X-API-Key": "test-secret-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["audit_id"] == audit_id

import pytest
from fastapi.testclient import TestClient
from app.main import app, calculate_discount

client = TestClient(app)


# --- UNIT TESTS (test the pure function directly) ---
def test_calculate_discount_valid():
    assert calculate_discount(100, 20) == 80.0


def test_calculate_discount_invalid():
    with pytest.raises(ValueError):
        calculate_discount(100, 150)


# --- INTEGRATION TESTS (test the full HTTP API route) ---
def test_health_endpoint():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "Tout est bon"}


def test_discount_endpoint():
    res = client.get("/discount?price=100&percent=25")
    assert res.status_code == 200
    assert res.json()["final"] == 75.0
